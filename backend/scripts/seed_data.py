from datetime import datetime, timedelta, timezone
import random
from bson import ObjectId

from database.mongo import init_db, get_db


def seed_activity_logs(user_id: str, days: int = 14) -> None:
    db = get_db()
    now = datetime.now(timezone.utc)
    docs = []
    for i in range(days):
        dt = now - timedelta(days=i)
        docs.append(
            {
                "user_id": user_id,
                "task_id": str(ObjectId()),
                "date": dt,
                "event": "daily_activity",
                "time_spent": random.randint(1, 6),
                "tasks_completed": random.randint(0, 5),
                "tasks_skipped": random.randint(0, 4),
            }
        )
    db.activity_logs.insert_many(docs)


if __name__ == "__main__":
    init_db()
    print("Import and call seed_activity_logs(user_id)")
