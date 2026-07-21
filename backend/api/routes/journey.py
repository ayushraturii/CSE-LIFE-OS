from datetime import datetime, timezone

from fastapi import APIRouter, Depends

from database.mongo import get_db
from services.dependencies import get_current_user

router = APIRouter()


@router.get("/road")
def journey_road(user: dict = Depends(get_current_user)):
    db = get_db()
    user_id = user["id"]

    courses_count = db.courses.count_documents({"user_id": user_id})
    topics_count = db.syllabus_topics.count_documents({"user_id": user_id})
    tasks_total = db.tasks.count_documents({"user_id": user_id})
    tasks_done = db.tasks.count_documents({"user_id": user_id, "status": "completed"})
    habits_count = db.habits.count_documents({"user_id": user_id})
    habit_marks = db.habit_logs.count_documents({"user_id": user_id})
    plans_count = db.plans.count_documents({"user_id": user_id})
    sessions_count = db.activity_logs.count_documents({"user_id": user_id, "started_at": {"$exists": True}})

    completion_rate = round((tasks_done / tasks_total) * 100, 2) if tasks_total else 0

    nodes = [
        {
            "id": "profile",
            "title": "Profile & Preferences",
            "status": "done",
            "hint": "Account created and settings available.",
        },
        {
            "id": "syllabus",
            "title": "Syllabus Structured",
            "status": "done" if topics_count > 0 else "in_progress" if courses_count > 0 else "locked",
            "hint": f"{courses_count} courses, {topics_count} topics parsed.",
        },
        {
            "id": "planner",
            "title": "Daily Plan Generated",
            "status": "done" if plans_count > 0 else "locked",
            "hint": f"{plans_count} plans generated so far.",
        },
        {
            "id": "execution",
            "title": "Task Execution",
            "status": "done" if tasks_done >= 5 else "in_progress" if tasks_done > 0 else "locked",
            "hint": f"Completed {tasks_done}/{tasks_total} tasks.",
        },
        {
            "id": "discipline",
            "title": "Habit Discipline",
            "status": "done" if habit_marks >= 7 else "in_progress" if habits_count > 0 else "locked",
            "hint": f"{habit_marks} habit check-ins logged.",
        },
        {
            "id": "interview_ready",
            "title": "Interview Readiness",
            "status": "done" if completion_rate >= 70 and sessions_count >= 10 else "in_progress",
            "hint": f"Completion {completion_rate}%, sessions {sessions_count}.",
        },
    ]

    done_nodes = len([node for node in nodes if node["status"] == "done"])
    progress = round((done_nodes / len(nodes)) * 100, 2)

    return {
        "progress": progress,
        "nodes": nodes,
        "next_action": next((node["title"] for node in nodes if node["status"] != "done"), "Keep momentum"),
        "updated_at": str(datetime.now(timezone.utc)),
    }
