-- Repeat-buyer rate and purchase revenue among identified customers
WITH customers AS (
    SELECT
        customer,
        COUNT(DISTINCT invoice) AS frequency,
        SUM(revenue) AS monetary
    FROM fact
    GROUP BY customer
)
SELECT
    COUNT(*) AS customers,
    100.0 * AVG(CASE WHEN frequency > 1 THEN 1.0 ELSE 0 END) AS repeat_pct,
    SUM(monetary) AS revenue
FROM customers;

-- Rank countries by qualifying purchase revenue
WITH totals AS (
    SELECT country, SUM(revenue) AS revenue
    FROM fact
    GROUP BY country
)
SELECT *, DENSE_RANK() OVER (ORDER BY revenue DESC) AS revenue_rank
FROM totals;
