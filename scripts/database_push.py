from pathlib import Path
import sqlite3
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

df = pd.read_csv(BASE_DIR / "data" / "processed_dataset.csv")

conn = sqlite3.connect(BASE_DIR / "database" / "customer_intelligence.db")

df.to_sql(
    "customer_intelligence",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

print("Data has been successfully pushed to the SQLite database.")