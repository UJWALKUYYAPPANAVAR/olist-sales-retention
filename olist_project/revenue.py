import pandas as pd, sqlite3
from pathlib import Path

folder = Path(__file__).parent
con = sqlite3.connect(Path.home() / "olist.db")

con.executescript("""
DROP VIEW IF EXISTS sales;
CREATE VIEW sales AS
SELECT c.customer_unique_id, o.order_id,
       o.order_purchase_timestamp AS order_date,
       i.product_id, i.price
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
JOIN order_items i ON o.order_id = i.order_id
WHERE o.order_status = 'delivered';
""")

monthly = pd.read_sql("""
    SELECT strftime('%Y-%m', order_date) AS month,
           COUNT(DISTINCT order_id) AS orders,
           ROUND(SUM(price)) AS revenue
    FROM sales GROUP BY month ORDER BY month
""", con)

categories = pd.read_sql("""
    SELECT COALESCE(t.product_category_name_english, 'unknown') AS category,
           COUNT(DISTINCT s.order_id) AS orders,
           ROUND(SUM(s.price)) AS revenue
    FROM sales s
    JOIN products p ON s.product_id = p.product_id
    LEFT JOIN product_category_name_translation t
           ON p.product_category_name = t.product_category_name
    GROUP BY category ORDER BY revenue DESC
""", con)

print(monthly.to_string(index=False))
print(categories.head(10).to_string(index=False))

monthly.to_csv(folder / "monthly_revenue.csv", index=False)
categories.to_csv(folder / "category_revenue.csv", index=False)