import pandas as pd, sqlite3
from pathlib import Path

folder = Path(__file__).parent
db = Path.home() / "olist.db"

con = sqlite3.connect(db)
for path in folder.rglob("*.csv"):
    name = path.stem.replace("olist_", "").replace("_dataset", "")
    if name == "geolocation":
        continue
    df = pd.read_csv(path)
    df.to_sql(name, con, if_exists="replace", index=False)
    print(name, len(df))
con.commit()
con.close()
print("Finished. Database saved at", db)