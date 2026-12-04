"""Simulate new incoming data: insert random cars into input_data.

Usage:
    python add_new_data.py        # adds 5 rows
    python add_new_data.py 10     # adds 10 rows
The next scheduled batch run will pick them up.
"""
import random
import sqlite3
import sys

from config import DB_PATH, FEATURE_VALUES, FEATURES

n = int(sys.argv[1]) if len(sys.argv) > 1 else 5
rows = [tuple(random.choice(FEATURE_VALUES[f]) for f in FEATURES) for _ in range(n)]

conn = sqlite3.connect(DB_PATH)
conn.executemany(
    f"INSERT INTO input_data ({', '.join(FEATURES)}) VALUES ({', '.join('?' * len(FEATURES))})",
    rows,
)
conn.commit()
total = conn.execute("SELECT COUNT(*) FROM input_data").fetchone()[0]
conn.close()
print(f"Added {n} new rows to input_data (total: {total})")
