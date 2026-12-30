import pandas as pd, sqlite3
from pathlib import Path

con = sqlite3.connect(Path.home() / "olist.db")

def show(title, query):
    print(f"\n--- {title} ---")
    print(pd.read_sql(query, con).to_string(index=False))

show("Order status", """
    SELECT order_status, COUNT(*) AS orders
    FROM orders
    GROUP BY order_status
    ORDER BY orders DESC
""")

show("Date range", """
    SELECT MIN(order_purchase_timestamp) AS first_order,
           MAX(order_purchase_timestamp) AS last_order
    FROM orders
""")

show("Customers", """
    SELECT COUNT(*) AS customer_ids,
           COUNT(DISTINCT customer_unique_id) AS real_customers
    FROM customers
""")

show("Missing delivery dates", """
    SELECT COUNT(*) AS delivered_without_date
    FROM orders
    WHERE order_status = 'delivered'
      AND order_delivered_customer_date IS NULL
""")