import sqlite3
import os

db_path = "data/persistence.db"
if os.path.exists(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT count(*) FROM champions")
    print(f"Champions count: {cursor.fetchone()[0]}")
    conn.close()
else:
    print("Database file does not exist.")
