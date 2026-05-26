import sqlite3
import pandas as pd
from pathlib import Path

# Project root
project_root = Path(__file__).resolve().parent.parent

# Database path
db_path = project_root / "database" / "audit.db"

# Connect to SQLite
conn = sqlite3.connect(db_path)

# CSV folder
data_folder = project_root / "data" / "raw"

# Load CSV files
tables = [
    "users",
    "purchase_requests",
    "approvals",
    "payments",
    "access_logs"
]

for table in tables:

    csv_path = data_folder / f"{table}.csv"

    df = pd.read_csv(csv_path)

    df.to_sql(table, conn, if_exists="replace", index=False)

    print(f"Loaded table: {table}")

conn.close()

print("\nAll tables loaded successfully!")