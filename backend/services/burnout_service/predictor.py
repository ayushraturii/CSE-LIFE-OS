from pathlib import Path
import joblib
import numpy as np

MODEL_PATH = Path(__file__).resolve().parents[2] / "ml" / "burnout_model.pkl"


def predict_burnout(features: dict) -> dict:
    model = joblib.load(MODEL_PATH)
    X = np.array(
        [[
            features["time_spent"],
            features["tasks_completed"],
            features["tasks_skipped"],
            features["inactive_days"],
            features["stress_level"],
        ]]
    )
    pred = model.predict(X)[0]
    proba = float(max(model.predict_proba(X)[0]))
    return {"burnout": pred, "confidence": round(proba, 4)}
