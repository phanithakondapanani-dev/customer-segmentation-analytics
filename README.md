# Customer Segmentation & E-commerce Analytics

Use purchase history to group customers by recency, frequency, and spend.

## Findings

The analysis retained **397,884 of 541,909 source rows** and identified **4,338 customers**. Repeat buyers accounted for 65.58% of customers, and median recency was 51 days.

- **Active repeat customers** numbered 1,725 and contributed £7.09 million of the £8.91 million in qualifying purchase revenue. This segment had at least three qualifying invoices and a purchase within 90 days.
- **1,449 customers were inactive for more than 90 days.** Their purchase history gives you a starting point for testing a win-back campaign.
- **The United Kingdom led reported revenue** at £7.31 million. Totals exclude cancellations, returns, nonpositive purchase lines, and rows without customer IDs. The revenue figure measures gross qualifying purchases.

## Dashboard preview

![Customer dashboard showing purchase revenue, repeat buyers, customer segments, top countries, and order frequency](docs/images/dashboard.png)

## Dataset and attribution

Daqing Chen (2015), [Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail), UCI Machine Learning Repository. [DOI 10.24432/C5BW33](https://doi.org/10.24432/C5BW33). Published under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This project filters the transactions and derives customer segments and aggregate metrics.

## Run the dashboard

Download and unzip **Online Retail** from UCI. Use the Excel workbook inside. Keep the original filename.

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

## Validation

The pipeline ran end to end on the sample above. Headline metrics and SQL exports were checked against calculations from the source file, and all three dashboard charts were rendered in Chrome.

## Project files

- `run.py` loads the data, calculates metrics, runs the SQLite queries, and builds the interactive Plotly dashboard.
- `sql/analysis.sql` contains the analysis queries.
- [Power BI instructions](powerbi.md) and [interview practice](interview.md) are optional.
- [Dataset details](data/README.md) list the required columns. Keep raw data and row-level exports local.

The starter implementation was AI-assisted. Review the analysis and explain the checks in your own words when presenting it.
