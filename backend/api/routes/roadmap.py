from datetime import datetime, timezone
from fastapi import APIRouter, Depends

from database.mongo import get_db
from models.schemas import RoadmapRequest
from services.dependencies import get_current_user
from services.roadmap_service.generator import generate_roadmap
from services.orchestration_service import trigger_user_created_event

router = APIRouter()


@router.get("")
def get_roadmap(user: dict = Depends(get_current_user)):
    db = get_db()
    roadmap = db.roadmaps.find_one({"user_id": user["id"]}, sort=[("created_at", -1)])
    if not roadmap:
        return {"roadmap": None}
    roadmap["id"] = str(roadmap.pop("_id"))
    return {"roadmap": roadmap}


@router.post("/generate")
def create_roadmap(payload: RoadmapRequest, user: dict = Depends(get_current_user)):
    db = get_db()
    generated = generate_roadmap(
        user_name=user["name"],
        current_level=payload.current_level,
        target_company=payload.target_company,
        duration_months=payload.duration_months,
    )
    doc = {
        "user_id": user["id"],
        "target_company": payload.target_company,
        "duration_months": payload.duration_months,
        "current_level": payload.current_level,
        "plan": generated,
        "created_at": datetime.now(timezone.utc),
    }
    res = db.roadmaps.insert_one(doc)

    task_docs = []
    for week in generated.get("weekly_plan", []):
        for task_text in week.get("tasks", []):
            task_docs.append(
                {
                    "user_id": user["id"],
                    "title": str(task_text),
                    "description": f"Roadmap Week {week['week']} focus: {week['focus']}",
                    "status": "pending",
                    "priority": "medium",
                    "tags": ["roadmap", "weekly", f"week-{week['week']}"],
                    "created_at": datetime.now(timezone.utc),
                    "updated_at": datetime.now(timezone.utc),
                }
            )
    if task_docs:
        db.tasks.insert_many(task_docs)

    trigger_user_created_event(user_id=user["id"], email=user["email"], name=user["name"])

    return {"roadmap_id": str(res.inserted_id), "plan": generated}
