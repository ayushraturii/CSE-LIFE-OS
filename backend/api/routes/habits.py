from datetime import datetime, timezone

from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException

from database.mongo import get_db
from models.schemas import HabitCreate, HabitUpdate
from services.dependencies import get_current_user

router = APIRouter()


@router.get("")
def list_habits(user: dict = Depends(get_current_user)):
    db = get_db()
    habits = list(db.habits.find({"user_id": user["id"]}).sort("created_at", -1))
    for habit in habits:
        habit["id"] = str(habit.pop("_id"))
    return {"habits": habits}


@router.post("")
def create_habit(payload: HabitCreate, user: dict = Depends(get_current_user)):
    db = get_db()
    doc = {
        "user_id": user["id"],
        "title": payload.title,
        "frequency": payload.frequency,
        "target_count": payload.target_count,
        "active": True,
        "streak": 0,
        "last_marked_date": None,
        "created_at": datetime.now(timezone.utc),
        "updated_at": datetime.now(timezone.utc),
    }
    result = db.habits.insert_one(doc)
    return {"id": str(result.inserted_id), "message": "Habit created"}


@router.patch("/{habit_id}")
def update_habit(habit_id: str, payload: HabitUpdate, user: dict = Depends(get_current_user)):
    db = get_db()
    habit = db.habits.find_one({"_id": ObjectId(habit_id), "user_id": user["id"]})
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")

    updates = {k: v for k, v in payload.model_dump().items() if v is not None}
    updates["updated_at"] = datetime.now(timezone.utc)
    db.habits.update_one({"_id": ObjectId(habit_id)}, {"$set": updates})
    return {"message": "Habit updated"}


@router.post("/{habit_id}/mark")
def mark_habit(habit_id: str, user: dict = Depends(get_current_user)):
    db = get_db()
    now = datetime.now(timezone.utc)
    habit = db.habits.find_one({"_id": ObjectId(habit_id), "user_id": user["id"]})
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")

    last = habit.get("last_marked_date")
    same_day = bool(last and str(last)[:10] == str(now)[:10])
    new_streak = habit.get("streak", 0) if same_day else habit.get("streak", 0) + 1

    db.habits.update_one(
        {"_id": ObjectId(habit_id)},
        {"$set": {"streak": new_streak, "last_marked_date": now, "updated_at": now}},
    )
    db.habit_logs.insert_one({"user_id": user["id"], "habit_id": habit_id, "date": now, "status": "done"})
    return {"message": "Habit marked", "streak": new_streak}


@router.delete("/{habit_id}")
def delete_habit(habit_id: str, user: dict = Depends(get_current_user)):
    db = get_db()
    res = db.habits.delete_one({"_id": ObjectId(habit_id), "user_id": user["id"]})
    if res.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Habit not found")
    return {"message": "Habit deleted"}
