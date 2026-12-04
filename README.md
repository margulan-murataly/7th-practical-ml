# Batch Prediction Pipeline — Car Evaluation

A batch ML pipeline that simulates a real production system. It reads new cars from a database, runs the trained model from Practical Task 6 ([6th-practical-ml](https://github.com/margulan-murataly/6th-practical-ml): OrdinalEncoder + Decision Tree on the UCI **Car Evaluation** dataset), writes the predicted acceptability back to the database and repeats automatically on a schedule.

## How it works

```
scheduler.py  --(every 5 min)-->  batch_predict.py  --(loads)-->  model.joblib (encoder + model)
                                        |
                          reads input_data / writes predictions
                                        v
                                SQLite: pipeline.db
```

Each run predicts only the rows of `input_data` that have **no prediction yet**, so no row is predicted twice and new data is picked up by the next run.

## Database

SQLite (`pipeline.db`), two tables:

**input_data** — one column per feature

| column | type | values |
|---|---|---|
| id | INTEGER, primary key | |
| buying | TEXT | low, med, high, vhigh |
| maint | TEXT | low, med, high, vhigh |
| doors | TEXT | 2, 3, 4, 5more |
| persons | TEXT | 2, 4, more |
| lug_boot | TEXT | small, med, big |
| safety | TEXT | low, med, high |

**predictions**

| column | type |
|---|---|
| id | INTEGER, primary key = `input_data.id` |
| prediction | TEXT (`unacc` / `acc` / `good` / `vgood`) |
| prediction_timestamp | TEXT (ISO date-time) |

## Project structure

- `config.py` — paths, features and their values, schedule interval
- `train.py` — trains the Practice 6 model and saves `model.joblib`
- `init_db.py` — creates the database and tables, inserts 20 sample cars
- `batch_predict.py` — the batch job: read → load model → predict → write
- `scheduler.py` — runs `batch_predict` every 5 minutes (Python scheduler)
- `add_new_data.py` — simulates new incoming cars
- `show_results.py` — prints input data with predictions
- `requirements.txt` — dependencies

## How to run

```bash
pip install -r requirements.txt

python train.py            # 1. train and save the model (or copy model.joblib from Practice 6)
python init_db.py          # 2. create the database with 20 cars
python scheduler.py        # 3. start the scheduler (runs now, then every 5 minutes)
```

In a second terminal, while the scheduler is running:

```bash
python add_new_data.py 5   # new data arrives
python show_results.py     # check what has been predicted
```

The next scheduled run predicts the new rows. For a quick demo use a 1-minute interval: `python scheduler.py --minutes 1`.

The batch job can also be run once by hand: `python batch_predict.py`.

## Example run

```
INFO | Scheduler started: batch job runs every 1 minute(s). Press Ctrl+C to stop.
INFO | Batch started
INFO | Read 4 new rows from input_data
INFO | Wrote 4 predictions (ids 21-24)
INFO | Batch started
INFO | Read 3 new rows from input_data
INFO | Wrote 3 predictions (ids 25-27)
```

Every run is also written to `batch.log`.

## Alternative scheduling with the operating system

Instead of `scheduler.py`, the job can be scheduled by the OS.

**Linux / macOS (cron), every 5 minutes:**

```
*/5 * * * * cd /path/to/car-batch-prediction && python3 batch_predict.py
```

**Windows (Task Scheduler), every 5 minutes:**

```
schtasks /create /sc minute /mo 5 /tn "CarBatchPrediction" /tr "python C:\path\to\car-batch-prediction\batch_predict.py"
```
