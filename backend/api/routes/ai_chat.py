from datetime import datetime, timezone
import json
from fastapi import APIRouter, Depends, Query

from database.mongo import get_db
from models.schemas import ChatRequest
from services.dependencies import get_current_user
from services.ai_service.chat import generate_assistant_reply
from services.orchestration_service import request_ai_chat_reply

router = APIRouter()


def _extract_reply_from_debug_excerpt(orchestrated: dict | None) -> str | None:
    if not orchestrated:
        return None
    raw = orchestrated.get("raw") or {}
    excerpt = raw.get("debug_raw_excerpt")
    if not excerpt or not isinstance(excerpt, str):
        return None
    try:
        payload = json.loads(excerpt)
    except Exception:
        return None
    text = (
        (payload.get("content") or {}).get("parts", [{}])[0].get("text")
        if isinstance(payload, dict)
        else None
    )
    if isinstance(text, str) and text.strip():
        return text.strip()
    return None


@router.get("/history")
def history(limit: int = Query(default=20, ge=1, le=100), user: dict = Depends(get_current_user)):
    db = get_db()
    chats = list(db.ai_chats.find({"user_id": user["id"]}).sort("created_at", -1).limit(limit))
    for chat in chats:
        chat["id"] = str(chat.pop("_id"))
    return {"chats": chats}


@router.post("/chat")
def chat(payload: ChatRequest, user: dict = Depends(get_current_user)):
    db = get_db()

    recent_tasks = list(db.tasks.find({"user_id": user["id"]}).sort("updated_at", -1).limit(5))
    recent_logs = list(db.activity_logs.find({"user_id": user["id"]}).sort("date", -1).limit(10))
    recent_chats = list(db.ai_chats.find({"user_id": user["id"]}).sort("created_at", -1).limit(8))
    burnout = db.burnout_scores.find_one({"user_id": user["id"]}, sort=[("date", -1)])

    context = {
        "recent_tasks": [
            {"title": t.get("title"), "status": t.get("status"), "priority": t.get("priority")}
            for t in recent_tasks
        ],
        "recent_activity": [
            {"event": l.get("event"), "time_spent": l.get("time_spent"), "date": str(l.get("date"))}
            for l in recent_logs
        ],
        "recent_chats": [
            {"message": c.get("message"), "response": c.get("response"), "created_at": str(c.get("created_at"))}
            for c in reversed(recent_chats)
        ],
        "burnout": burnout.get("score") if burnout else "UNKNOWN",
    }

    orchestrated = request_ai_chat_reply(
        {
            "user_id": user["id"],
            "user_name": user["name"],
            "goal": user.get("goal", ""),
            "message": payload.message,
            "context": context,
        }
    )

    reply = orchestrated.get("reply") if orchestrated.get("ok") else None
    if reply == "I could not generate a reply right now. Please try again.":
        recovered = _extract_reply_from_debug_excerpt(orchestrated)
        if recovered:
            reply = recovered
    if not reply:
        reply = generate_assistant_reply(
            user_name=user["name"],
            message=payload.message,
            context=context,
            goal=user.get("goal", ""),
        )

    db.ai_chats.insert_one(
        {
            "user_id": user["id"],
            "message": payload.message,
            "response": reply,
            "reply_source": orchestrated.get("source", "backend-openai-fallback") if orchestrated else "backend-openai-fallback",
            "context": context,
            "created_at": datetime.now(timezone.utc),
        }
    )
    return {
        "response": reply,
        "context": context,
        "reply_source": orchestrated.get("source", "backend-openai-fallback") if orchestrated else "backend-openai-fallback",
        "orchestration": {
            "ok": orchestrated.get("ok"),
            "status": orchestrated.get("status"),
            "url": orchestrated.get("url"),
            "error": orchestrated.get("error"),
            "raw": orchestrated.get("raw"),
        },
    }
