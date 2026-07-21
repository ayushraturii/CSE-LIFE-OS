import json
import logging
import httpx

from utils.config import get_settings

logger = logging.getLogger(__name__)


def _fallback_reply(user_name: str, message: str, context: dict, goal: str) -> str:
    return (
        f"{user_name}, goal: {goal or 'Not set'}. "
        f"You asked: '{message}'. "
        f"Recent tasks: {len(context.get('recent_tasks', []))}, burnout risk: {context.get('burnout')}. "
        "Next step: complete one high-priority task in the next 45 minutes."
    )


def generate_assistant_reply(user_name: str, message: str, context: dict, goal: str) -> str:
    settings = get_settings()

    if not settings.openai_api_key:
        return _fallback_reply(user_name, message, context, goal)

    prompt = {
        "role": "system",
        "content": "You are a concise career assistant. Use context and give concrete action steps.",
    }
    user_msg = {
        "role": "user",
        "content": json.dumps({"user_name": user_name, "goal": goal, "message": message, "context": context}),
    }

    try:
        with httpx.Client(timeout=30) as client:
            resp = client.post(
                "https://api.openai.com/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {settings.openai_api_key}",
                    "Content-Type": "application/json",
                },
                json={"model": settings.openai_model, "messages": [prompt, user_msg], "temperature": 0.4},
            )
            resp.raise_for_status()
            data = resp.json()
            return data["choices"][0]["message"]["content"]
    except Exception as exc:
        logger.exception("OpenAI chat generation failed: %s", exc)
        return _fallback_reply(user_name, message, context, goal)
