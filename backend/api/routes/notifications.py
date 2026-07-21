from datetime import datetime, timezone

from fastapi import APIRouter, Depends

from database.mongo import get_db
from models.schemas import NotificationCreate
from services.dependencies import get_current_user

router = APIRouter()


@router.get("")
def list_notifications(user: dict = Depends(get_current_user)):
    db = get_db()
    items = list(db.notifications.find({"user_id": user["id"]}).sort("created_at", -1).limit(50))
    for item in items:
        item["id"] = str(item.pop("_id"))
    return {"notifications": items}


@router.post("")
def create_notification(payload: NotificationCreate, user: dict = Depends(get_current_user)):
    db = get_db()
    doc = {
        "user_id": user["id"],
        "title": payload.title,
        "message": payload.message,
        "channel": payload.channel,
        "schedule_at": payload.schedule_at,
        "status": "scheduled",
        "created_at": datetime.now(timezone.utc),
    }
    result = db.notifications.insert_one(doc)
    return {"id": str(result.inserted_id), "message": "Notification scheduled"}
