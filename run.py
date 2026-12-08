import pandas as pd
from pathlib import Path
import sqlite3
import plotly.express as px
import html
import argparse

BASE = Path(__file__).resolve().parent


def analyze(raw):
    d = raw.rename(
        columns={
            "InvoiceNo": "invoice",
            "StockCode": "stock",
            "Quantity": "quantity",
            "InvoiceDate": "date",
            "UnitPrice": "price",
            "CustomerID": "customer",
            "Country": "country",
        }
    )
    d = d[
        ["invoice", "stock", "quantity", "date", "price", "customer", "country"]
    ].copy()
    d["date"] = pd.to_datetime(d.date, errors="raise")
    d["invoice"] = d.invoice.astype(str)
    for c in ["quantity", "price"]:
        d[c] = pd.to_numeric(d[c], errors="raise")
    d = d.loc[
        d.customer.notna()
        & ~d.invoice.str.upper().str.startswith("C")
        & (d.quantity > 0)
        & (d.price > 0)
    ].copy()
    d["customer"] = d.customer.astype(str)
    d["revenue"] = d.quantity * d.price
    anchor = d.date.max().normalize() + pd.Timedelta(days=1)
    r = d.groupby("customer", as_index=False).agg(
        last_purchase=("date", "max"),
        frequency=("invoice", "nunique"),
        monetary=("revenue", "sum"),
    )
    r["recency"] = (anchor - r.last_purchase.dt.normalize()).dt.days
    # Simple transparent rules, not a predictive model.
    r["segment"] = "Occasional"
    r.loc[r.recency > 90, "segment"] = "Inactive 90+ days"
    r.loc[(r.recency <= 90) & (r.frequency >= 3), "segment"] = "Active repeat"
    r.loc[(r.recency <= 30) & (r.frequency == 1), "segment"] = "New/recent single-order"
    seg = r.groupby("segment", as_index=False).agg(
        customers=("customer", "count"), revenue=("monetary", "sum")
    )
    country = d.groupby("country", as_index=False).revenue.sum().nlargest(10, "revenue")
    hist = (
        r.assign(frequency_band=r.frequency.clip(upper=10))
        .groupby("frequency_band", as_index=False)
        .agg(customers=("customer", "count"))
    )
    return (
        d,
        {
            "Customer RFM": r,
            "Segments": seg,
            "Top countries": country,
            "Order frequency (10 = 10+)": hist,
        },
        {
            "Identified customers": len(r),
            "Gross purchase revenue GBP": d.revenue.sum(),
            "Repeat buyer %": 100 * (r.frequency > 1).mean(),
            "Median recency days": r.recency.median(),
        },
        [
            ("Segments", "segment", "customers", "bar"),
            ("Top countries", "country", "revenue", "bar"),
            ("Order frequency (10 = 10+)", "frequency_band", "customers", "bar"),
        ],
    )


def main():
    parser = argparse.ArgumentParser(description="Build the analytics dashboard.")
    parser.add_argument(
        "dataset",
        nargs="?",
        type=Path,
        default=BASE / "data" / "input.xlsx",
        help="Path to the downloaded dataset, in quotes if it contains spaces.",
    )
    src = parser.parse_args().dataset
    suffix = src.suffix.lower()
    if suffix not in (".csv", ".xlsx"):
        parser.error("Choose a dataset ending in " + ", ".join((".csv", ".xlsx")))
    if not src.is_file():
        parser.error(
            f"Dataset not found: {src}. Download it using the README link and pass its path."
        )
    raw = (
        pd.read_csv(src, encoding="utf-8-sig")
        if suffix == ".csv"
        else pd.read_excel(src)
    )
    data, tables, kpis, charts = analyze(raw)
    out = BASE / "output"
    out.mkdir(exist_ok=True)
    data.to_csv(out / "fact.csv", index=False)
    with sqlite3.connect(out / "analysis.sqlite") as conn:
        data.to_sql("fact", conn, if_exists="replace", index=False)
        for i, query in enumerate(
            (BASE / "sql" / "analysis.sql").read_text().split(";")
        ):
            if query.strip():
                pd.read_sql_query(query, conn).to_csv(
                    out / f"sql_result_{i+1}.csv", index=False
                )
    for i, (name, table) in enumerate(tables.items()):
        table.to_csv(out / f"table_{i+1}.csv", index=False)
    parts = [
        '<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Customer Segmentation & E-commerce Analytics</title><style>body{font-family:system-ui;background:#f3f6fa;color:#16304a;margin:0;padding:32px}main{max-width:1200px;margin:auto}.cards{display:flex;gap:12px;flex-wrap:wrap}.kpi,section{background:white;padding:20px;border-radius:10px;margin:12px 0}.kpi{flex:1;min-width:130px}strong{display:block;font-size:26px}small{color:#53677c}</style></head><body><main><h1>Customer Segmentation & E-commerce Analytics</h1>',
        '<p>Public dataset portfolio analysis · Hover and zoom charts to explore</p><div class="cards">',
    ]
    for name, value in kpis.items():
        parts.append(
            f'<div class="kpi"><small>{html.escape(name)}</small><strong>{value:,.2f}</strong></div>'
        )
    parts.append(
        "</div><p>Source rows: "
        + str(len(raw))
        + " · Analyzed rows: "
        + str(len(data))
        + "</p>"
    )
    for i, (name, x, y, kind) in enumerate(charts):
        fig = (px.line if kind == "line" else px.bar)(
            tables[name], x=x, y=y, title=name, template="plotly_white"
        )
        parts.append(
            "<section>"
            + fig.to_html(
                full_html=False,
                include_plotlyjs=True if i == 0 else False,
                config={"responsive": True},
            )
            + "</section>"
        )
    parts.append(
        '<p>Source: <a href="https://archive.ics.uci.edu/dataset/352/online+retail">https://archive.ics.uci.edu/dataset/352/online+retail</a></p></main></body></html>'
    )
    (out / "dashboard.html").write_text("".join(parts), encoding="utf-8")
    print("Source rows:", len(raw), "Analyzed rows:", len(data))
    print(kpis)


if __name__ == "__main__":
    main()
