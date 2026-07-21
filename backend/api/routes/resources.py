from datetime import datetime, timezone

from fastapi import APIRouter, Depends

from database.mongo import get_db
from models.schemas import ResourceMarkRequest
from services.dependencies import get_current_user
from services.learning_resources import build_resources, summarize_resource_completion

router = APIRouter()


def _today_key() -> str:
    return str(datetime.now(timezone.utc))[:10]


@router.get("/today")
def today_resources(user: dict = Depends(get_current_user)):
    db = get_db()
    today = _today_key()

    plan = db.plans.find_one({"user_id": user["id"], "date": today}, sort=[("created_at", -1)])
    plan_items = (plan or {}).get("items", [])

    resources = build_resources(plan_items=plan_items, preferred_topics=user.get("preferred_topics", []))
    done_logs = list(db.study_resource_logs.find({"user_id": user["id"], "date": today}))
    done_links = {log.get("link") for log in done_logs}

    enriched = []
    for item in resources:
        enriched.append({**item, "done": item.get("link") in done_links})

    return {
        "date": today,
        "resources": enriched,
        "completion": summarize_resource_completion(done_logs),
    }


@router.post("/mark-done")
def mark_done(payload: ResourceMarkRequest, user: dict = Depends(get_current_user)):
    db = get_db()
    today = _today_key()

    existing = db.study_resource_logs.find_one(
        {"user_id": user["id"], "date": today, "link": payload.link}
    )
    if existing:
        return {"message": "Already marked done"}

    db.study_resource_logs.insert_one(
        {
            "user_id": user["id"],
            "date": today,
            "title": payload.title,
            "link": payload.link,
            "source": payload.source,
            "topic": payload.title.lower(),
            "created_at": datetime.now(timezone.utc),
        }
    )
    return {"message": "Marked done"}


@router.get("/history")
def history(user: dict = Depends(get_current_user)):
    db = get_db()
    logs = list(db.study_resource_logs.find({"user_id": user["id"]}).sort("created_at", -1).limit(100))
    for log in logs:
        log["id"] = str(log.pop("_id"))
    return {"logs": logs}
