from datetime import datetime, timedelta, timezone
from fastapi import APIRouter, Depends

from database.mongo import get_db
from services.dependencies import get_current_user

router = APIRouter()


@router.get("/summary")
def summary(user: dict = Depends(get_current_user)):
    db = get_db()

    total_tasks = db.tasks.count_documents({"user_id": user["id"]})
    completed_tasks = db.tasks.count_documents({"user_id": user["id"], "status": "completed"})
    pending_tasks = db.tasks.count_documents({"user_id": user["id"], "status": "pending"})

    seven_days_ago = datetime.now(timezone.utc) - timedelta(days=7)
    logs = list(db.activity_logs.find({"user_id": user["id"], "date": {"$gte": seven_days_ago}}))
    total_time = sum(log.get("time_spent", 0) for log in logs)

    burnout = db.burnout_scores.find_one({"user_id": user["id"]}, sort=[("date", -1)])
    burnout_payload = {"score": "UNKNOWN", "confidence": 0}
    if burnout:
        burnout_payload = {
            "score": burnout.get("score", "UNKNOWN"),
            "confidence": burnout.get("confidence", 0),
            "date": str(burnout.get("date")) if burnout.get("date") else None,
        }

    completion_rate = (completed_tasks / total_tasks * 100) if total_tasks else 0

    return {
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks,
        "pending_tasks": pending_tasks,
        "completion_rate": round(completion_rate, 2),
        "time_spent_last_7_days": total_time,
        "burnout": burnout_payload,
    }


@router.get("/activity-trend")
def activity_trend(user: dict = Depends(get_current_user)):
    db = get_db()
    fourteen_days_ago = datetime.now(timezone.utc) - timedelta(days=14)
    logs = list(
        db.activity_logs.find({"user_id": user["id"], "date": {"$gte": fourteen_days_ago}}).sort("date", 1)
    )

    trend = []
    for log in logs:
        trend.append(
            {
                "date": str(log.get("date"))[:10],
                "time_spent": log.get("time_spent", 0),
                "tasks_completed": log.get("tasks_completed", 0),
                "tasks_skipped": log.get("tasks_skipped", 0),
            }
        )
    return {"trend": trend}


@router.get("/progress-pipe")
def progress_pipe(user: dict = Depends(get_current_user)):
    db = get_db()
    days = []
    now = datetime.now(timezone.utc)
    for i in range(13, -1, -1):
        day = now - timedelta(days=i)
        day_key = str(day)[:10]
        total = db.tasks.count_documents({"user_id": user["id"], "created_at": {"$lte": day}})
        done = db.tasks.count_documents(
            {"user_id": user["id"], "status": "completed", "updated_at": {"$lte": day}}
        )
        completion = round((done / total * 100), 2) if total else 0
        days.append({"date": day_key, "completion": completion, "workload": total})
    return {"days": days}


@router.get("/habit-consistency")
def habit_consistency(user: dict = Depends(get_current_user)):
    db = get_db()
    fourteen_days_ago = datetime.now(timezone.utc) - timedelta(days=14)
    logs = list(db.habit_logs.find({"user_id": user["id"], "date": {"$gte": fourteen_days_ago}}))
    habits = list(db.habits.find({"user_id": user["id"], "active": True}))
    streak_total = sum(h.get("streak", 0) for h in habits)
    return {
        "active_habits": len(habits),
        "marks_last_14_days": len(logs),
        "streak_total": streak_total,
    }


@router.get("/coding-heatmap")
def coding_heatmap(user: dict = Depends(get_current_user)):
    db = get_db()
    github = list(db.github_activity.find({"user_id": user["id"]}).sort("fetched_at", -1).limit(60))
    leetcode = list(db.leetcode_activity.find({"user_id": user["id"]}).sort("fetched_at", -1).limit(60))
    gh_profile = db.github_profiles.find_one({"user_id": user["id"]}) or {}
    gh_top_repos = db.github_top_repos.find_one({"user_id": user["id"]}) or {}
    lc_profile = db.leetcode_profiles.find_one({"user_id": user["id"]}) or {}

    for item in github:
        item["id"] = str(item.pop("_id"))
        if item.get("fetched_at") is not None:
            item["fetched_at"] = str(item["fetched_at"])

    for item in leetcode:
        item["id"] = str(item.pop("_id"))
        if item.get("fetched_at") is not None:
            item["fetched_at"] = str(item["fetched_at"])

    gh_profile.pop("_id", None)
    if gh_profile.get("updated_at") is not None:
        gh_profile["updated_at"] = str(gh_profile["updated_at"])

    gh_top_repos.pop("_id", None)
    if gh_top_repos.get("updated_at") is not None:
        gh_top_repos["updated_at"] = str(gh_top_repos["updated_at"])

    lc_profile.pop("_id", None)
    if lc_profile.get("updated_at") is not None:
        lc_profile["updated_at"] = str(lc_profile["updated_at"])

    return {
        "github_activity_count": len(github),
        "leetcode_activity_count": len(leetcode),
        "github_samples": github[:10],
        "leetcode_samples": leetcode[:10],
        "github_profile": gh_profile if gh_profile else None,
        "github_top_repositories": gh_top_repos.get("repos", []),
        "leetcode_profile": lc_profile if lc_profile else None,
    }
