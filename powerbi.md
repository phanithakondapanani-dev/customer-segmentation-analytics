# Power BI and Excel practice

Run the Python pipeline first. In Power BI Desktop (Windows), import `output/fact.csv` and name the table `fact`. Set dates as Date or Date/Time, numeric fields as appropriate, and identifiers as text. Create each measure below separately in Modeling > New measure. Format percentages as percentage (not whole numbers). Add cards for measures and charts matching the HTML dashboard. Add slicers for relevant categorical fields; verify totals against the Python output with filters cleared. Save your own PBIX locally and publish only if the data terms and your account permit it.

```DAX
Revenue GBP = SUM(fact[revenue])
Customers = DISTINCTCOUNT(fact[customer])
Repeat Buyers = COUNTROWS(FILTER(VALUES(fact[customer]), CALCULATE(DISTINCTCOUNT(fact[invoice])) > 1))
Repeat Buyer Rate = DIVIDE([Repeat Buyers], [Customers])
```

Excel: import fact.csv via Data > From Text/CSV, make a PivotTable, group by category/department/country as appropriate, and sum numeric metrics. For distinct counts use the Data Model; do not average subgroup rates. Compare with SQL outputs and record any differences.
