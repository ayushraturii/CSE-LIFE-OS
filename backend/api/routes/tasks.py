from datetime import datetime, timezone
from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException

from database.mongo import get_db
from models.schemas import TaskCreate, TaskUpdate
from services.dependencies import get_current_user
from services.orchestration_service import trigger_task_completed_event

router = APIRouter()


@router.get("")
def list_tasks(user: dict = Depends(get_current_user)):
    db = get_db()
    tasks = list(db.tasks.find({"user_id": user["id"]}).sort("created_at", -1))
    for task in tasks:
        task["id"] = str(task.pop("_id"))
    return {"tasks": tasks}


@router.post("")
def create_task(payload: TaskCreate, user: dict = Depends(get_current_user)):
    db = get_db()
    doc = {
        "user_id": user["id"],
        "title": payload.title,
        "description": payload.description,
        "status": "pending",
        "due_date": payload.due_date,
        "priority": payload.priority,
        "tags": payload.tags,
        "created_at": datetime.now(timezone.utc),
        "updated_at": datetime.now(timezone.utc),
    }
    result = db.tasks.insert_one(doc)
    return {"id": str(result.inserted_id), "message": "Task created"}


@router.patch("/{task_id}")
def update_task(task_id: str, payload: TaskUpdate, user: dict = Depends(get_current_user)):
    db = get_db()
    task = db.tasks.find_one({"_id": ObjectId(task_id), "user_id": user["id"]})
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")

    update_data = {k: v for k, v in payload.model_dump().items() if v is not None}
    if update_data:
        update_data["updated_at"] = datetime.now(timezone.utc)
        db.tasks.update_one({"_id": ObjectId(task_id)}, {"$set": update_data})

    if update_data.get("status") == "completed":
        db.activity_logs.insert_one(
            {
                "user_id": user["id"],
                "task_id": task_id,
                "date": datetime.now(timezone.utc),
                "event": "task_completed",
                "time_spent": 1,
                "tasks_completed": 1,
                "tasks_skipped": 0,
            }
        )
        trigger_task_completed_event(task_id=task_id, user_id=user["id"])

    return {"message": "Task updated"}


@router.delete("/{task_id}")
def delete_task(task_id: str, user: dict = Depends(get_current_user)):
    db = get_db()
    res = db.tasks.delete_one({"_id": ObjectId(task_id), "user_id": user["id"]})
    if res.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted"}
