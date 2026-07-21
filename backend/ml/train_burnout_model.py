from pathlib import Path
import random
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "burnout_dataset.csv"
MODEL_PATH = BASE_DIR / "burnout_model.pkl"


def generate_dummy_dataset(rows: int = 400) -> pd.DataFrame:
    records = []
    for _ in range(rows):
        time_spent = random.randint(1, 12)
        tasks_completed = random.randint(0, 8)
        tasks_skipped = random.randint(0, 8)
        inactive_days = random.randint(0, 5)
        stress_level = random.randint(1, 5)
        risk_score = (
            (time_spent > 8)
            + (tasks_completed < 2)
            + (tasks_skipped > 3)
            + (inactive_days > 2)
            + (stress_level > 3)
        )
        burnout = "HIGH" if risk_score >= 3 else "LOW"
        records.append(
            {
                "time_spent": time_spent,
                "tasks_completed": tasks_completed,
                "tasks_skipped": tasks_skipped,
                "inactive_days": inactive_days,
                "stress_level": stress_level,
                "burnout": burnout,
            }
        )
    return pd.DataFrame(records)


def train() -> None:
    data = generate_dummy_dataset()
    data.to_csv(DATASET_PATH, index=False)
    X = data[["time_spent", "tasks_completed", "tasks_skipped", "inactive_days", "stress_level"]]
    y = data["burnout"]

    model = RandomForestClassifier(n_estimators=200, random_state=42)
    model.fit(X, y)
    joblib.dump(model, MODEL_PATH)


if __name__ == "__main__":
    train()
    print(f"Saved model to: {MODEL_PATH}")
