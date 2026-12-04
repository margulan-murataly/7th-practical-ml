"""Batch prediction job.

1. connects to the database
2. reads input rows that have no prediction yet
3. loads the trained model (Decision Tree + OrdinalEncoder from Practice 6)
4. generates predictions
5. writes results into the predictions table
"""
import logging
import sqlite3
from datetime import datetime

import joblib
import pandas as pd

from config import DB_PATH, FEATURES, LOG_PATH, MODEL_PATH

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[logging.FileHandler(LOG_PATH, encoding="utf-8"), logging.StreamHandler()],
)
log = logging.getLogger("batch")


def run_batch() -> int:
    """Run one batch. Returns the number of new predictions written."""
    log.info("Batch started")

    # 1. connect to the database
    conn = sqlite3.connect(DB_PATH)
    try:
        # 2. read input data that has not been predicted yet
        query = f"""
            SELECT i.id, {", ".join("i." + f for f in FEATURES)}
            FROM input_data i
            LEFT JOIN predictions p ON p.id = i.id
            WHERE p.id IS NULL
            ORDER BY i.id
        """
        df = pd.read_sql_query(query, conn)
        if df.empty:
            log.info("No new rows to predict")
            return 0
        log.info("Read %d new rows from input_data", len(df))

        # 3. load the trained model and its encoder
        artifact = joblib.load(MODEL_PATH)
        model, encoder = artifact["model"], artifact["encoder"]

        # 4. generate predictions
        X = encoder.transform(df[FEATURES])
        predictions = model.predict(X)
        timestamp = datetime.now().isoformat(timespec="seconds")
        results = [
            (int(row_id), str(pred), timestamp)
            for row_id, pred in zip(df["id"], predictions)
        ]

        # 5. write results into the predictions table
        conn.executemany(
            "INSERT INTO predictions (id, prediction, prediction_timestamp) VALUES (?, ?, ?)",
            results,
        )
        conn.commit()
        log.info("Wrote %d predictions (ids %d-%d)", len(results), results[0][0], results[-1][0])
        return len(results)
    except Exception:
        log.exception("Batch failed")
        raise
    finally:
        conn.close()


if __name__ == "__main__":
    run_batch()
