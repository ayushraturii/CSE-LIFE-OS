from fastapi import Depends, Header, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from bson import ObjectId

from database.mongo import get_db
from services.auth_service import decode_token
from utils.config import get_settings

security = HTTPBearer()


def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)) -> dict:
    token = credentials.credentials
    try:
        payload = decode_token(token)
    except Exception as exc:
        raise HTTPException(status_code=401, detail="Invalid token") from exc

    db = get_db()
    user = db.users.find_one({"_id": ObjectId(payload["sub"])})
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    user["id"] = str(user.pop("_id"))
    user.pop("password", None)
    return user


def verify_internal_event_token(x_event_token: str = Header(default="")) -> bool:
    settings = get_settings()
    if not settings.internal_event_token or x_event_token != settings.internal_event_token:
        raise HTTPException(status_code=401, detail="Invalid internal event token")
    return True
