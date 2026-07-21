from datetime import datetime, timezone

from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException

from database.mongo import get_db
from models.schemas import ActivityStartRequest, ActivityStopRequest
from services.dependencies import get_current_user

router = APIRouter()


@router.post("/start")
def start_activity(payload: ActivityStartRequest, user: dict = Depends(get_current_user)):
    db = get_db()
    now = datetime.now(timezone.utc)
    doc = {
        "user_id": user["id"],
        "task_id": payload.task_id,
        "topic": payload.topic,
        "started_at": now,
        "ended_at": None,
        "duration_minutes": 0,
        "interruptions": 0,
        "focus_score": 0,
        "pomodoro_minutes": payload.pomodoro_minutes,
        "notes": "",
    }
    result = db.activity_logs.insert_one(doc)
    return {"session_id": str(result.inserted_id), "started_at": str(now)}


@router.post("/stop")
def stop_activity(payload: ActivityStopRequest, user: dict = Depends(get_current_user)):
    db = get_db()
    session = db.activity_logs.find_one({"_id": ObjectId(payload.session_id), "user_id": user["id"]})
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")

    now = datetime.now(timezone.utc)
    started_at = session.get("started_at", now)
    if getattr(started_at, "tzinfo", None) is None:
        duration_minutes = max(1, int((datetime.utcnow() - started_at).total_seconds() / 60))
    else:
        duration_minutes = max(1, int((now - started_at).total_seconds() / 60))
    interruptions = payload.interruptions
    focus_score = max(0, min(100, 100 - interruptions * 8 - max(0, duration_minutes - 60) // 5))

    db.activity_logs.update_one(
        {"_id": ObjectId(payload.session_id)},
        {
            "$set": {
                "ended_at": now,
                "duration_minutes": duration_minutes,
                "interruptions": interruptions,
                "focus_score": focus_score,
                "notes": payload.notes,
                "date": now,
                "time_spent": round(duration_minutes / 60, 2),
                "tasks_completed": 0,
                "tasks_skipped": 0,
                "event": "study_session",
            }
        },
    )
    return {"message": "Session stopped", "duration_minutes": duration_minutes, "focus_score": focus_score}


@router.get("")
def list_sessions(user: dict = Depends(get_current_user)):
    db = get_db()
    sessions = list(db.activity_logs.find({"user_id": user["id"], "started_at": {"$exists": True}}).sort("started_at", -1).limit(100))
    for session in sessions:
        session["id"] = str(session.pop("_id"))
    return {"sessions": sessions}
