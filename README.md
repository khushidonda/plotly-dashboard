# Global Sales Analytics — Plotly / Dash Dashboard

A fully interactive 5-chart dashboard built with Plotly and Dash.

---

## Charts included
- Line chart — monthly revenue trend (2023 vs 2024)
- Grouped bar chart — revenue by product category
- Donut chart — regional market share
- Scatter plot — customer spend vs purchase frequency
- Heatmap — sales intensity by day and hour

---

## Setup & run (3 steps)

### Step 1 — Make sure Python is installed
Open your terminal and check:
```
python --version
```
You need Python 3.8 or higher. Download from https://python.org if needed.

### Step 2 — Install dependencies
In your terminal, navigate to this folder and run:
```
pip install -r requirements.txt
```

### Step 3 — Run the dashboard
```
python app.py
```
Then open your browser and go to:
```
http://127.0.0.1:8050
```

---

## Folder structure
```
plotly_dashboard/
├── app.py            ← main dashboard file
├── requirements.txt  ← dependencies
└── README.md         ← this file
```

---

## Customise the data
All data is at the top of `app.py` under the `# DATA` section.
Replace the sample numbers with your own CSV or database values.

---

## Deploy online (to share the link)
Use Render (free tier):
1. Push this folder to a GitHub repo
2. Go to https://render.com → New Web Service
3. Connect your repo, set build command: `pip install -r requirements.txt`
4. Set start command: `python app.py`
5. Done — you get a public URL to add to your portfolio!
