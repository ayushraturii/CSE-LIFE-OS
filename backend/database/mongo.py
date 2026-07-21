from pymongo import MongoClient
from pymongo.database import Database

from utils.config import get_settings

_client = None
_db = None


def init_db() -> None:
    global _client, _db
    settings = get_settings()
    _client = MongoClient(settings.mongodb_uri)
    _db = _client[settings.mongodb_db_name]
    _ensure_indexes()


def get_db() -> Database:
    if _db is None:
        init_db()
    return _db


def _ensure_indexes() -> None:
    db = get_db()
    db.users.create_index("email", unique=True)
    db.tasks.create_index([("user_id", 1), ("status", 1)])
    db.activity_logs.create_index([("user_id", 1), ("date", -1)])
    db.burnout_scores.create_index([("user_id", 1), ("date", -1)])
    db.ai_chats.create_index([("user_id", 1), ("created_at", -1)])
    db.habits.create_index([("user_id", 1), ("active", 1)])
    db.habit_logs.create_index([("user_id", 1), ("date", -1)])
    db.courses.create_index([("user_id", 1), ("name", 1)])
    db.syllabus_topics.create_index([("user_id", 1), ("course_id", 1)])
    db.plans.create_index([("user_id", 1), ("date", -1)])
    db.notifications.create_index([("user_id", 1), ("created_at", -1)])
    db.study_resource_logs.create_index([("user_id", 1), ("date", -1)])
    db.study_resource_logs.create_index([("user_id", 1), ("link", 1), ("date", 1)], unique=True)
