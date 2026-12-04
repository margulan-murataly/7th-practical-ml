"""Train the Car Evaluation model exactly as in Practical Task 6 and save model.joblib.

If you already have model.joblib from Practice 6 (6th-practical-ml), you can
just copy it into this folder instead of running this script.
"""
import joblib
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OrdinalEncoder
from sklearn.tree import DecisionTreeClassifier
from ucimlrepo import fetch_ucirepo

from config import FEATURE_VALUES, FEATURES, MODEL_PATH

car = fetch_ucirepo(id=19)                     # UCI Car Evaluation dataset
X = car.data.features[FEATURES]
y = car.data.targets["class"]

encoder = OrdinalEncoder(categories=list(FEATURE_VALUES.values()))
X_encoded = encoder.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_encoded, y, test_size=0.2, random_state=42, stratify=y
)

model = DecisionTreeClassifier(criterion="entropy", random_state=42)
model.fit(X_train, y_train)
print(f"Test accuracy: {accuracy_score(y_test, model.predict(X_test)):.3f}")

joblib.dump({"model": model, "encoder": encoder}, MODEL_PATH)
print(f"Model and encoder saved to {MODEL_PATH.name}")
