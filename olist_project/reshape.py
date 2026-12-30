import pandas as pd
from pathlib import Path

folder = Path(__file__).parent
df = pd.read_csv(folder / "retention.csv")

long = df.melt(id_vars="cohort", var_name="months_after",
               value_name="retention_pct").dropna()
long["months_after"] = long["months_after"].astype(int)

long.to_csv(folder / "retention_long.csv", index=False)
print(long.head())