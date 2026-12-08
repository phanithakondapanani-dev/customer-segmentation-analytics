# Customer Segmentation & E-commerce Analytics

Use purchase history to group customers by recency, frequency, and spend.

## Run the dashboard

Download the dataset from [UCI Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail). Download and unzip **Online Retail**, then use the Excel workbook inside. Keep the original filename.

Open a terminal in this project folder. With Python 3.10 or newer, use the block for your computer. Replace the quoted example with the actual file path.

**macOS / Linux**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python run.py "/path/to/Online Retail.xlsx"
```

**Windows PowerShell**

```powershell
py -3 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe run.py "C:\path\to\Online Retail.xlsx"
```

Open `output/dashboard.html` in your browser. For future runs, use just the last command. The `output/` folder also contains the cleaned data, summary tables, and SQL results.

## Validated sample results

541,909 source rows, 397,884 qualifying purchase lines, 4,338 identified customers, £8,911,407.90 gross purchase revenue, and 65.58% repeat buyers. Revenue omits returns and purchases without a customer ID. Dataset by Chen (2015), CC BY 4.0, DOI 10.24432/C5BW33.

## Project files

- `run.py` loads the data, calculates metrics, runs the SQLite queries, and builds the interactive Plotly dashboard.
- `sql/analysis.sql` contains the analysis queries.
- [Power BI instructions](powerbi.md) and [interview practice](interview.md) are optional.
- [Dataset details](data/README.md) list the required columns. Keep raw data and row-level exports local.

The starter implementation was AI-assisted. Review the analysis and explain the checks in your own words when presenting it.
