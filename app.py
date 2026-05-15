import dash
from dash import dcc, html, Input, Output
import plotly.graph_objects as go
import random

app = dash.Dash(__name__, title="Global Sales Analytics Dashboard")

# ── DATA ──────────────────────────────────────────────────────────────────────

months = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']

revenue = {
    '2023': [210,195,230,280,310,340,290,320,370,400,450,520],
    '2024': [260,240,285,340,370,410,360,395,440,480,530,620],
}

categories = ['Electronics','Clothing','Home & Garden','Sports','Beauty']
cat_revenue = {
    '2023': [420,180,130,90,80],
    '2024': [520,220,160,110,100],
}

regions    = ['North America','Europe','Asia Pacific','Latin America','Middle East']
reg_vals   = [38, 27, 22, 8, 5]
reg_colors = ['#378ADD','#1D9E75','#7F77DD','#D85A30','#D4537E']

random.seed(42)
freq  = [random.randint(2, 20) for _ in range(60)]
spend = [round(f * 4.2 + random.uniform(-10, 30)) for f in freq]
sizes = [max(8, round(s / 8)) for s in spend]
group = ['Low' if f < 7 else 'Mid' if f < 13 else 'High' for f in freq]

days  = ['Mon','Tue','Wed','Thu','Fri','Sat','Sun']
hours = ['6am','8am','10am','12pm','2pm','4pm','6pm','8pm','10pm']
heat_z = [
    [12,28,45,62,58,44,30,18, 8],
    [15,32,50,68,64,48,35,22,10],
    [14,30,48,65,61,46,32,20, 9],
    [16,34,52,70,66,50,37,24,11],
    [18,36,55,74,70,54,40,28,14],
    [ 8,14,22,30,28,40,55,48,32],
    [ 5, 8,12,18,16,28,42,38,22],
]

# ── COLORS ────────────────────────────────────────────────────────────────────

BLUE   = '#378ADD'
GREEN  = '#1D9E75'
GRAY   = '#888780'
ORANGE = '#D85A30'

def base_axes():
    return dict(
        gridcolor='#f0f0f0',
        showline=False,
        zeroline=False,
    )

# ── CHART BUILDERS ────────────────────────────────────────────────────────────

def build_line(year='2024'):
    fig = go.Figure()
    if year in ('2023', 'both'):
        fig.add_trace(go.Scatter(
            x=months, y=revenue['2023'], name='2023',
            mode='lines+markers',
            line=dict(color=GRAY, width=2, dash='dot'),
            marker=dict(size=5, color=GRAY),
            hovertemplate='%{x}: $%{y}K<extra>2023</extra>',
        ))
    if year in ('2024', 'both'):
        fig.add_trace(go.Scatter(
            x=months, y=revenue['2024'], name='2024',
            mode='lines+markers',
            line=dict(color=BLUE, width=2.5),
            marker=dict(size=7, color=BLUE, symbol='circle'),
            hovertemplate='%{x}: $%{y}K<extra>2024</extra>',
        ))
    fig.update_layout(
        paper_bgcolor='white', plot_bgcolor='white',
        font=dict(family='Inter, system-ui, sans-serif', size=12, color='#444'),
        margin=dict(t=20, r=16, b=40, l=50),
        showlegend=True,
        legend=dict(orientation='h', y=-0.25, font=dict(size=11)),
        xaxis=base_axes(),
        yaxis=dict(tickprefix='$', ticksuffix='K', **base_axes()),
    )
    return fig


def build_bar(year='2024'):
    fig = go.Figure()
    if year in ('2023', 'both'):
        fig.add_trace(go.Bar(
            x=categories, y=cat_revenue['2023'], name='2023',
            marker_color=GRAY,
            hovertemplate='%{x}: $%{y}K<extra>2023</extra>',
        ))
    if year in ('2024', 'both'):
        fig.add_trace(go.Bar(
            x=categories, y=cat_revenue['2024'], name='2024',
            marker_color=GREEN,
            hovertemplate='%{x}: $%{y}K<extra>2024</extra>',
        ))
    fig.update_layout(
        paper_bgcolor='white', plot_bgcolor='white',
        font=dict(family='Inter, system-ui, sans-serif', size=12, color='#444'),
        barmode='group',
        showlegend=True,
        legend=dict(orientation='h', y=-0.35, font=dict(size=11)),
        margin=dict(t=20, r=16, b=60, l=50),
        xaxis=dict(tickangle=-20, **base_axes()),
        yaxis=dict(tickprefix='$', ticksuffix='K', **base_axes()),
    )
    return fig


def build_pie():
    fig = go.Figure(go.Pie(
        labels=regions,
        values=reg_vals,
        hole=0.45,
        marker=dict(colors=reg_colors),
        textinfo='label+percent',
        textfont=dict(size=11),
        hovertemplate='%{label}: %{value}%<extra></extra>',
    ))
    fig.update_layout(
        paper_bgcolor='white', plot_bgcolor='white',
        font=dict(family='Inter, system-ui, sans-serif', size=12, color='#444'),
        showlegend=False,
        margin=dict(t=20, r=8, b=8, l=8),
    )
    return fig


def build_scatter():
    color_map = {'Low': ORANGE, 'Mid': BLUE, 'High': GREEN}
    fig = go.Figure()
    for g in ['Low', 'Mid', 'High']:
        idx = [i for i, v in enumerate(group) if v == g]
        fig.add_trace(go.Scatter(
            x=[freq[i] for i in idx],
            y=[spend[i] for i in idx],
            name=g,
            mode='markers',
            marker=dict(
                size=[sizes[i] for i in idx],
                color=color_map[g],
                opacity=0.75,
                line=dict(width=0.5, color='white'),
            ),
            hovertemplate='Freq: %{x}/mo<br>Spend: $%{y}<extra>' + g + '</extra>',
        ))
    fig.update_layout(
        paper_bgcolor='white', plot_bgcolor='white',
        font=dict(family='Inter, system-ui, sans-serif', size=12, color='#444'),
        margin=dict(t=20, r=16, b=50, l=50),
        showlegend=True,
        legend=dict(orientation='h', y=-0.3, font=dict(size=11)),
        xaxis=dict(title='Purchase frequency (per month)', **base_axes()),
        yaxis=dict(title='Avg spend ($)', **base_axes()),
    )
    return fig


def build_heatmap():
    fig = go.Figure(go.Heatmap(
        z=heat_z,
        x=hours,
        y=days,
        colorscale=[[0, '#E6F1FB'], [0.5, BLUE], [1, '#042C53']],
        showscale=True,
        colorbar=dict(thickness=10, len=0.8, tickfont=dict(size=10)),
        hovertemplate='%{y} %{x}: %{z} orders<extra></extra>',
    ))
    fig.update_layout(
        paper_bgcolor='white', plot_bgcolor='white',
        font=dict(family='Inter, system-ui, sans-serif', size=12, color='#444'),
        margin=dict(t=20, r=60, b=40, l=50),
        xaxis=dict(side='bottom'),
    )
    return fig


# ── STYLES ────────────────────────────────────────────────────────────────────

CARD = {
    'background': 'white',
    'border': '1px solid #e8e8e8',
    'borderRadius': '12px',
    'padding': '16px 20px',
}

METRIC = {
    'background': '#f7f7f5',
    'borderRadius': '8px',
    'padding': '16px',
    'flex': '1',
    'minWidth': '140px',
}

# ── LAYOUT ────────────────────────────────────────────────────────────────────

app.layout = html.Div(
    style={'fontFamily': 'Inter,system-ui,sans-serif', 'background': '#f3f2ee', 'minHeight': '100vh', 'padding': '24px'},
    children=[

        # header
        html.Div(style={'display':'flex','justifyContent':'space-between','alignItems':'flex-start','flexWrap':'wrap','gap':'12px','marginBottom':'20px'}, children=[
            html.Div([
                html.H1('Global sales analytics', style={'margin':'0','fontSize':'22px','fontWeight':'500','color':'#1a1a1a'}),
                html.P('Retail · Jan 2023 – Dec 2024 · Interactive Plotly / Dash dashboard', style={'margin':'4px 0 0','fontSize':'13px','color':'#666'}),
            ]),
            html.Div(style={'display':'flex','alignItems':'center','gap':'10px','flexWrap':'wrap'}, children=[
                html.Span('Live', style={'fontSize':'11px','padding':'3px 10px','borderRadius':'20px','background':'#eaf3de','color':'#3B6D11','fontWeight':'500'}),
                html.Label('Year ', style={'fontSize':'12px','color':'#666'}),
                dcc.Dropdown(
                    id='year-filter',
                    options=[
                        {'label': '2024', 'value': '2024'},
                        {'label': '2023', 'value': '2023'},
                        {'label': 'Both',  'value': 'both'},
                    ],
                    value='2024',
                    clearable=False,
                    style={'width': '90px', 'fontSize': '13px'},
                ),
            ]),
        ]),

        # metrics row
        html.Div(style={'display':'flex','gap':'12px','marginBottom':'16px','flexWrap':'wrap'}, children=[
            html.Div(style=METRIC, children=[html.P('Total revenue',   style={'margin':'0 0 4px','fontSize':'12px','color':'#666'}), html.P('$5.82M',      style={'margin':'0','fontSize':'22px','fontWeight':'500'}), html.P('↑ 22% YoY',      style={'margin':'3px 0 0','fontSize':'12px','color':'#1D9E75'})]),
            html.Div(style=METRIC, children=[html.P('Orders placed',   style={'margin':'0 0 4px','fontSize':'12px','color':'#666'}), html.P('91,440',      style={'margin':'0','fontSize':'22px','fontWeight':'500'}), html.P('↑ 14% YoY',      style={'margin':'3px 0 0','fontSize':'12px','color':'#1D9E75'})]),
            html.Div(style=METRIC, children=[html.P('Avg order value', style={'margin':'0 0 4px','fontSize':'12px','color':'#666'}), html.P('$63.7',       style={'margin':'0','fontSize':'22px','fontWeight':'500'}), html.P('↓ 4% YoY',       style={'margin':'3px 0 0','fontSize':'12px','color':'#D85A30'})]),
            html.Div(style=METRIC, children=[html.P('Top category',    style={'margin':'0 0 4px','fontSize':'12px','color':'#666'}), html.P('Electronics', style={'margin':'0','fontSize':'18px','fontWeight':'500'}), html.P('38% of revenue', style={'margin':'3px 0 0','fontSize':'12px','color':'#666'})]),
        ]),

        # line chart — full width
        html.Div(style={**CARD, 'marginBottom': '16px'}, children=[
            html.P('Monthly revenue trend', style={'margin':'0 0 2px','fontSize':'13px','fontWeight':'500'}),
            html.P('Line chart — hover for details, drag to zoom', style={'margin':'0 0 10px','fontSize':'11px','color':'#888'}),
            dcc.Graph(id='line-chart', figure=build_line(), config={'displayModeBar': False}, style={'height': '260px'}),
        ]),

        # bar + pie
        html.Div(style={'display':'grid','gridTemplateColumns':'1fr 1fr','gap':'16px','marginBottom':'16px'}, children=[
            html.Div(style=CARD, children=[
                html.P('Revenue by category', style={'margin':'0 0 2px','fontSize':'13px','fontWeight':'500'}),
                html.P('Grouped bar chart', style={'margin':'0 0 10px','fontSize':'11px','color':'#888'}),
                dcc.Graph(id='bar-chart', figure=build_bar(), config={'displayModeBar': False}, style={'height': '260px'}),
            ]),
            html.Div(style=CARD, children=[
                html.P('Market share by region', style={'margin':'0 0 2px','fontSize':'13px','fontWeight':'500'}),
                html.P('Donut chart', style={'margin':'0 0 10px','fontSize':'11px','color':'#888'}),
                dcc.Graph(id='pie-chart', figure=build_pie(), config={'displayModeBar': False}, style={'height': '260px'}),
            ]),
        ]),

        # scatter + heatmap
        html.Div(style={'display':'grid','gridTemplateColumns':'1fr 1fr','gap':'16px'}, children=[
            html.Div(style=CARD, children=[
                html.P('Customer spend vs frequency', style={'margin':'0 0 2px','fontSize':'13px','fontWeight':'500'}),
                html.P('Scatter plot — bubble size = order value', style={'margin':'0 0 10px','fontSize':'11px','color':'#888'}),
                dcc.Graph(id='scatter-chart', figure=build_scatter(), config={'displayModeBar': False}, style={'height': '260px'}),
            ]),
            html.Div(style=CARD, children=[
                html.P('Sales heatmap', style={'margin':'0 0 2px','fontSize':'13px','fontWeight':'500'}),
                html.P('Day × hour intensity — weekly pattern', style={'margin':'0 0 10px','fontSize':'11px','color':'#888'}),
                dcc.Graph(id='heat-chart', figure=build_heatmap(), config={'displayModeBar': False}, style={'height': '260px'}),
            ]),
        ]),

    ]
)

# ── CALLBACK — only line + bar change with year filter ────────────────────────

@app.callback(
    Output('line-chart', 'figure'),
    Output('bar-chart',  'figure'),
    Input('year-filter', 'value'),
)
def update_year_charts(year):
    return build_line(year), build_bar(year)


# ── RUN ───────────────────────────────────────────────────────────────────────

if __name__ == '__main__':
    app.run(debug=True)
