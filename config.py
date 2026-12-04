"""Shared settings for the batch prediction pipeline."""
from pathlib import Path

BASE_DIR = Path(__file__).parent
DB_PATH = BASE_DIR / "pipeline.db"       # SQLite database file
MODEL_PATH = BASE_DIR / "model.joblib"   # {"model": DecisionTree, "encoder": OrdinalEncoder} from Practice 6
LOG_PATH = BASE_DIR / "batch.log"

# Car Evaluation features and their allowed values (same order as in Practice 6)
FEATURE_VALUES = {
    "buying":   ["low", "med", "high", "vhigh"],
    "maint":    ["low", "med", "high", "vhigh"],
    "doors":    ["2", "3", "4", "5more"],
    "persons":  ["2", "4", "more"],
    "lug_boot": ["small", "med", "big"],
    "safety":   ["low", "med", "high"],
}
FEATURES = list(FEATURE_VALUES)

SCHEDULE_MINUTES = 5                     # how often the batch job runs
