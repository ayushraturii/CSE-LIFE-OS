from datetime import datetime, timedelta, timezone

from fastapi import APIRouter, Depends

from database.mongo import get_db
from services.dependencies import get_current_user

router = APIRouter()


@router.get("/system-overview")
def system_overview(user: dict = Depends(get_current_user)):
    db = get_db()
    week_ago = datetime.now(timezone.utc) - timedelta(days=7)

    return {
        "users_count": db.users.count_documents({}),
        "tasks_count": db.tasks.count_documents({}),
        "plans_count": db.plans.count_documents({}),
        "activity_last_7_days": db.activity_logs.count_documents({"date": {"$gte": week_ago}}),
        "ai_chats_count": db.ai_chats.count_documents({}),
        "generated_at": str(datetime.now(timezone.utc)),
    }


@router.get("/export-snapshot")
def export_snapshot(user: dict = Depends(get_current_user)):
    db = get_db()
    return {
        "users": db.users.count_documents({}),
        "tasks": db.tasks.count_documents({}),
        "habits": db.habits.count_documents({}),
        "courses": db.courses.count_documents({}),
        "topics": db.syllabus_topics.count_documents({}),
        "plans": db.plans.count_documents({}),
    }
