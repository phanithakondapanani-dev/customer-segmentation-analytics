# Customer Segmentation & E-commerce Analytics

Guided portfolio project using a publicly accessible dataset. The starter implementation is AI-assisted; reproduce it, validate results, and document your own changes before presenting it as completed work.

## Business objective
Customer Segmentation & E-commerce Analytics: answer the business questions in the interview guide with reproducible metrics and practical recommendations.

## Setup (Python 3.10+)
1. Download Online Retail.xlsx from UCI (CC BY 4.0, Chen 2015, DOI 10.24432/C5BW33). Save as data/input.xlsx.
2. `python -m venv .venv` and activate it (`source .venv/bin/activate` on macOS; `.venv\Scripts\activate` on Windows).
3. `pip install -r requirements.txt`
4. `python run.py`
5. Open `output/dashboard.html` in a browser. SQL results and clean fact CSV are also generated.

## Files
- `run.py`: preparation, aggregation, SQL execution and interactive HTML dashboard generation.
- `sql/analysis.sql`: SQLite queries.
- `powerbi.md`: report construction and DAX measures.
- `interview.md`: practice and validation.

## Results to document after running
Record source and analyzed row counts, key metrics, three findings with supporting numbers, two recommendations, and one limitation. Do not invent results. Add your own dashboard screenshot after validating totals.

## Data attribution
https://archive.ics.uci.edu/dataset/352/online+retail

## Publish
Create a public GitHub repo under your own account. Upload this directory (excluding raw data and row-level outputs). After reviewing source terms and output contents, copy `output/dashboard.html` to `docs/index.html`, commit it and enable GitHub Pages from main /docs. Add its actual URL to this README and resume. The HTML uses Plotly, not Power BI; create the Power BI version separately.
