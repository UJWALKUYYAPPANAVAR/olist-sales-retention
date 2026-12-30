import pandas as pd
from pathlib import Path

df = pd.read_csv(Path(__file__).parent / "delivery.csv")

print(df.groupby("delivery").agg(
    orders=("order_id", "count"),
    avg_review=("review_score", "mean")).round(2))