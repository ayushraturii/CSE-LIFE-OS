from datetime import datetime, timezone

from fastapi import APIRouter, Depends

from database.mongo import get_db
from models.schemas import PlannerGenerateRequest
from services.dependencies import get_current_user

router = APIRouter()


def _to_date_string(dt: datetime | None = None) -> str:
    value = dt or datetime.now(timezone.utc)
    return str(value)[:10]


@router.post("/generate")
def generate_plan(payload: PlannerGenerateRequest, user: dict = Depends(get_current_user)):
    db = get_db()
    day_key = payload.date or _to_date_string()

    pending_tasks = list(
        db.tasks.find({"user_id": user["id"], "status": "pending"}).sort([("priority", -1), ("created_at", 1)]).limit(8)
    )
    habits = list(db.habits.find({"user_id": user["id"], "active": True}).limit(3))
    topics = list(db.syllabus_topics.find({"user_id": user["id"]}).sort("difficulty", -1).limit(5))

    items = []
    hour_cursor = 7
    for task in pending_tasks[:4]:
        items.append(
            {
                "slot": f"{hour_cursor:02d}:00-{hour_cursor+1:02d}:00",
                "title": task.get("title"),
                "type": "task",
                "priority": task.get("priority", "medium"),
            }
        )
        hour_cursor += 1

    for topic in topics[:2]:
        items.append(
            {
                "slot": f"{hour_cursor:02d}:00-{hour_cursor+1:02d}:00",
                "title": f"Topic Drill: {topic.get('title')}",
                "type": "topic",
                "priority": topic.get("difficulty", "medium"),
            }
        )
        hour_cursor += 1

    for habit in habits[:2]:
        items.append(
            {
                "slot": f"{hour_cursor:02d}:00-{hour_cursor+1:02d}:00",
                "title": f"Habit: {habit.get('title')}",
                "type": "habit",
                "priority": "medium",
            }
        )
        hour_cursor += 1

    plan_doc = {
        "user_id": user["id"],
        "date": day_key,
        "status": "generated",
        "items": items,
        "created_at": datetime.now(timezone.utc),
    }
    db.plans.insert_one(plan_doc)
    return {"date": day_key, "items": items, "count": len(items)}


@router.get("/today")
def get_today_plan(user: dict = Depends(get_current_user)):
    db = get_db()
    today = _to_date_string()
    plan = db.plans.find_one({"user_id": user["id"], "date": today}, sort=[("created_at", -1)])
    if not plan:
        return {"plan": {"date": today, "items": []}}
    plan["id"] = str(plan.pop("_id"))
    return {"plan": plan}


@router.get("/weekly")
def weekly(user: dict = Depends(get_current_user)):
    db = get_db()
    plans = list(db.plans.find({"user_id": user["id"]}).sort("created_at", -1).limit(7))
    for plan in plans:
        plan["id"] = str(plan.pop("_id"))
    return {"plans": plans}
