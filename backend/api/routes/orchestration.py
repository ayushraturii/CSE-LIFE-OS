from datetime import datetime, timezone

from fastapi import APIRouter, Depends

from database.mongo import get_db
from services.dependencies import get_current_user
from services.orchestration_service import trigger_ai_chat_event, trigger_task_completed_event
from services.dependencies import verify_internal_event_token

router = APIRouter()


@router.post("/task-complete-event")
def task_complete_event(task_id: str, user: dict = Depends(get_current_user)):
    return trigger_task_completed_event(task_id=task_id, user_id=user["id"])


@router.post("/ai-chat-event")
def ai_chat_event(message: str, user: dict = Depends(get_current_user)):
    return trigger_ai_chat_event(user_id=user["id"], message=message)


@router.post("/internal/generate-plan")
def internal_generate_plan(
    user_id: str,
    _: bool = Depends(verify_internal_event_token),
):
    db = get_db()
    pending_tasks = list(
        db.tasks.find({"user_id": user_id, "status": "pending"}).sort([("priority", -1), ("created_at", 1)]).limit(6)
    )
    items = []
    hour = 7
    for task in pending_tasks:
        items.append({"slot": f"{hour:02d}:00-{hour+1:02d}:00", "title": task.get("title"), "type": "task"})
        hour += 1
    db.plans.insert_one(
        {
            "user_id": user_id,
            "date": str(datetime.now(timezone.utc))[:10],
            "status": "generated",
            "items": items,
            "created_at": datetime.now(timezone.utc),
        }
    )
    return {"message": "Plan generated", "items": len(items)}


@router.post("/internal/create-notification")
def internal_create_notification(
    user_id: str,
    title: str,
    message: str,
    _: bool = Depends(verify_internal_event_token),
):
    db = get_db()
    res = db.notifications.insert_one(
        {
            "user_id": user_id,
            "title": title,
            "message": message,
            "channel": "in_app",
            "status": "scheduled",
            "created_at": datetime.now(timezone.utc),
        }
    )
    return {"id": str(res.inserted_id), "message": "Notification created"}


@router.post("/internal/sync-integrations")
def internal_sync_integrations(
    user_id: str,
    _: bool = Depends(verify_internal_event_token),
):
    db = get_db()
    now = datetime.now(timezone.utc)
    db.github_activity.insert_one(
        {
            "user_id": user_id,
            "source": "github",
            "event_type": "ScheduleSync",
            "repo": "auto-sync",
            "created_at": str(now),
            "fetched_at": now,
        }
    )
    db.leetcode_activity.insert_one(
        {
            "user_id": user_id,
            "source": "leetcode",
            "problems_solved": 1,
            "difficulty_breakdown": {"easy": 1, "medium": 0, "hard": 0},
            "date": str(now)[:10],
            "fetched_at": now,
        }
    )
    return {"message": "Integration sync entries stored"}
