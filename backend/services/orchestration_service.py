import httpx

from utils.config import get_settings

EVENT_PATHS = {
    "user_created": "user-created",
    "task_completed": "task-completed",
    "ai_chat": "ai-chat",
}


def _safe_post(url: str, payload: dict) -> dict:
    try:
        with httpx.Client(timeout=10) as client:
            resp = client.post(url, json=payload)
            return {"ok": resp.is_success, "status": resp.status_code, "url": url}
    except Exception as exc:
        return {"ok": False, "error": str(exc), "url": url}


def emit_event(event_name: str, payload: dict) -> dict:
    settings = get_settings()
    provider = settings.orchestration_provider

    if provider == "make":
        if not settings.make_webhook_url:
            return {"ok": False, "error": "MAKE_WEBHOOK_URL is not configured"}
        # Make.com receives one webhook with event + payload body.
        return _safe_post(settings.make_webhook_url, {"event": event_name, "payload": payload})

    # Default provider: n8n. Route by event-specific webhook path.
    path = EVENT_PATHS.get(event_name)
    if not path:
        return {"ok": False, "error": f"Unknown event: {event_name}"}
    return _safe_post(f"{settings.n8n_base_url}/{path}", payload)


def trigger_user_created_event(user_id: str, email: str, name: str) -> dict:
    return emit_event("user_created", {"user_id": user_id, "email": email, "name": name})


def trigger_task_completed_event(task_id: str, user_id: str) -> dict:
    return emit_event("task_completed", {"task_id": task_id, "user_id": user_id})


def trigger_ai_chat_event(user_id: str, message: str) -> dict:
    return emit_event("ai_chat", {"user_id": user_id, "message": message})


def request_ai_chat_reply(payload: dict) -> dict:
    settings = get_settings()
    provider = settings.orchestration_provider

    if provider == "make":
        if not settings.make_webhook_url:
            return {"ok": False, "error": "MAKE_WEBHOOK_URL is not configured"}
        try:
            with httpx.Client(timeout=25) as client:
                resp = client.post(
                    settings.make_webhook_url,
                    json={"event": "ai_chat", "payload": payload},
                )
                resp.raise_for_status()
                data = resp.json() if resp.content else {}
                return {
                    "ok": True,
                    "status": resp.status_code,
                    "url": settings.make_webhook_url,
                    "reply": data.get("reply") or data.get("response"),
                    "source": data.get("source") or data.get("model_used") or "make",
                    "raw": data,
                }
        except Exception as exc:
            return {"ok": False, "error": str(exc), "url": settings.make_webhook_url}

    try:
        with httpx.Client(timeout=25) as client:
            url = f"{settings.n8n_base_url}/{EVENT_PATHS['ai_chat']}"
            resp = client.post(url, json=payload)
            resp.raise_for_status()
            if resp.content:
                try:
                    data = resp.json()
                except Exception:
                    data = {"response_text": resp.text}
            else:
                data = {}
            return {
                "ok": True,
                "status": resp.status_code,
                "url": url,
                "reply": data.get("reply") or data.get("response"),
                "source": data.get("source") or data.get("model_used") or "n8n",
                "raw": data,
            }
    except Exception as exc:
        return {"ok": False, "error": str(exc), "url": f"{settings.n8n_base_url}/{EVENT_PATHS['ai_chat']}"}
