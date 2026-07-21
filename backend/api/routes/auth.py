from datetime import datetime, timezone
from fastapi import APIRouter, HTTPException

from database.mongo import get_db
from models.schemas import RegisterRequest, LoginRequest, AuthResponse
from services.auth_service import hash_password, verify_password, create_access_token

router = APIRouter()


@router.post("/register", response_model=AuthResponse)
def register(payload: RegisterRequest):
    db = get_db()
    if db.users.find_one({"email": payload.email}):
        raise HTTPException(status_code=409, detail="Email already exists")

    doc = {
        "name": payload.name,
        "email": payload.email,
        "password": hash_password(payload.password),
        "goal": payload.goal,
        "semester": payload.semester,
        "timezone": payload.timezone,
        "preferred_topics": ["DSA", "Projects", "System Design"],
        "daily_study_hours": 4,
        "notification_channel": "in_app",
        "theme": "lifeos",
        "github_username": "",
        "leetcode_username": "",
        "created_at": datetime.now(timezone.utc),
    }
    result = db.users.insert_one(doc)
    token = create_access_token(str(result.inserted_id), payload.email)

    user = {
        "id": str(result.inserted_id),
        "name": payload.name,
        "email": payload.email,
        "goal": payload.goal,
        "semester": payload.semester,
        "timezone": payload.timezone,
    }
    return AuthResponse(access_token=token, user=user)


@router.post("/login", response_model=AuthResponse)
def login(payload: LoginRequest):
    db = get_db()
    user = db.users.find_one({"email": payload.email})
    if not user or not verify_password(payload.password, user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token(str(user["_id"]), user["email"])
    clean_user = {
        "id": str(user["_id"]),
        "name": user["name"],
        "email": user["email"],
        "goal": user.get("goal", ""),
        "semester": user.get("semester", ""),
        "timezone": user.get("timezone", "Asia/Kolkata"),
    }
    return AuthResponse(access_token=token, user=clean_user)
