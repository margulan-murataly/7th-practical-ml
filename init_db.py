"""Create the SQLite database with the input_data and predictions tables
and fill input_data with sample cars."""
import random
import sqlite3

from config import DB_PATH, FEATURE_VALUES, FEATURES

N_INITIAL_ROWS = 20

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

cur.executescript("""
DROP TABLE IF EXISTS predictions;
DROP TABLE IF EXISTS input_data;

CREATE TABLE input_data (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    buying    TEXT NOT NULL,
    maint     TEXT NOT NULL,
    doors     TEXT NOT NULL,
    persons   TEXT NOT NULL,
    lug_boot  TEXT NOT NULL,
    safety    TEXT NOT NULL
);

CREATE TABLE predictions (
    id                    INTEGER PRIMARY KEY REFERENCES input_data(id),
    prediction            TEXT NOT NULL,
    prediction_timestamp  TEXT NOT NULL
);
""")

random.seed(42)
rows = [tuple(random.choice(FEATURE_VALUES[f]) for f in FEATURES) for _ in range(N_INITIAL_ROWS)]
cur.executemany(
    f"INSERT INTO input_data ({', '.join(FEATURES)}) VALUES ({', '.join('?' * len(FEATURES))})",
    rows,
)
conn.commit()

print(f"Database created: {DB_PATH.name}")
print(f"Inserted {cur.execute('SELECT COUNT(*) FROM input_data').fetchone()[0]} rows into input_data")
conn.close()
