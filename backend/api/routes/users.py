from datetime import datetime, timezone

from bson import ObjectId
from fastapi import APIRouter, Depends

from database.mongo import get_db
from models.schemas import UserPreferenceUpdate
from services.dependencies import get_current_user

router = APIRouter()


def _clean_user(user: dict) -> dict:
    user["id"] = str(user.pop("_id"))
    user.pop("password", None)
    return user


@router.get("/me")
def me(user: dict = Depends(get_current_user)):
    return {"user": user}


@router.patch("/me/preferences")
def update_preferences(payload: UserPreferenceUpdate, user: dict = Depends(get_current_user)):
    db = get_db()
    updates = {k: v for k, v in payload.model_dump().items() if v is not None}
    if updates:
        updates["updated_at"] = datetime.now(timezone.utc)
        db.users.update_one({"_id": ObjectId(user["id"])}, {"$set": updates})

    updated = db.users.find_one({"_id": ObjectId(user["id"])})
    return {"user": _clean_user(updated)}
