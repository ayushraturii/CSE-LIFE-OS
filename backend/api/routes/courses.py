from datetime import datetime, timezone

from bson import ObjectId
from fastapi import APIRouter, Depends, HTTPException

from database.mongo import get_db
from models.schemas import CourseCreate, SyllabusParseRequest
from services.dependencies import get_current_user

router = APIRouter()


def _parse_topics(raw_text: str) -> list[dict]:
    lines = [line.strip(" -\t") for line in raw_text.splitlines() if line.strip()]
    topics = []
    for idx, line in enumerate(lines, start=1):
        difficulty = "easy"
        l = line.lower()
        if any(x in l for x in ["dp", "graph", "system design", "compiler", "advanced"]):
            difficulty = "hard"
        elif any(x in l for x in ["tree", "dbms", "os", "network", "oop"]):
            difficulty = "medium"
        topics.append({"order": idx, "title": line, "difficulty": difficulty, "estimated_hours": 2 if difficulty == "easy" else 4 if difficulty == "medium" else 6})
    return topics


@router.get("")
def list_courses(user: dict = Depends(get_current_user)):
    db = get_db()
    courses = list(db.courses.find({"user_id": user["id"]}).sort("created_at", -1))
    for course in courses:
        course["id"] = str(course.pop("_id"))
    return {"courses": courses}


@router.post("")
def create_course(payload: CourseCreate, user: dict = Depends(get_current_user)):
    db = get_db()
    doc = {
        "user_id": user["id"],
        "name": payload.name,
        "code": payload.code,
        "semester": payload.semester,
        "created_at": datetime.now(timezone.utc),
    }
    result = db.courses.insert_one(doc)
    return {"id": str(result.inserted_id), "message": "Course created"}


@router.post("/syllabus/parse")
def parse_syllabus(payload: SyllabusParseRequest, user: dict = Depends(get_current_user)):
    db = get_db()
    course = db.courses.find_one({"_id": ObjectId(payload.course_id), "user_id": user["id"]})
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    topics = _parse_topics(payload.raw_text)
    preview_topics = [dict(topic) for topic in topics]
    for topic in topics:
        topic.update(
            {
                "user_id": user["id"],
                "course_id": payload.course_id,
                "created_at": datetime.now(timezone.utc),
            }
        )
    if topics:
        db.syllabus_topics.insert_many(topics)

    return {"message": "Syllabus parsed", "topics_count": len(topics), "topics": preview_topics[:10]}


@router.get("/syllabus/{course_id}")
def get_syllabus_topics(course_id: str, user: dict = Depends(get_current_user)):
    db = get_db()
    topics = list(db.syllabus_topics.find({"user_id": user["id"], "course_id": course_id}).sort("order", 1))
    for topic in topics:
        topic["id"] = str(topic.pop("_id"))
    return {"topics": topics}
