import json

import httpx

from utils.config import get_settings


def build_news_query(goal: str, preferred_topics: list[str]) -> str:
    topics = [topic for topic in preferred_topics if topic]
    fallback = "software engineering OR AI OR coding interview OR computer science"
    if not topics and not goal:
        return fallback

    settings = get_settings()
    if not settings.openai_api_key:
        joined = " OR ".join(topics[:6])
        return f"{joined} OR {goal}" if joined else goal

    prompt = {
        "role": "system",
        "content": (
            "Return only one search query for tech education/career news. "
            "Use OR keywords, max 14 words."
        ),
    }
    user_msg = {
        "role": "user",
        "content": json.dumps({"goal": goal, "preferred_topics": topics}),
    }

    try:
        with httpx.Client(timeout=15) as client:
            resp = client.post(
                "https://api.openai.com/v1/chat/completions",
                headers={"Authorization": f"Bearer {settings.openai_api_key}"},
                json={"model": settings.openai_model, "messages": [prompt, user_msg], "temperature": 0.2},
            )
            resp.raise_for_status()
            content = resp.json()["choices"][0]["message"]["content"].strip().replace("\n", " ")
            return content[:180] if content else fallback
    except Exception:
        joined = " OR ".join(topics[:6])
        return f"{joined} OR {goal}" if joined else fallback


def generate_news_with_ai(goal: str, preferred_topics: list[str]) -> list[dict]:
    settings = get_settings()
    topics = [topic for topic in preferred_topics if topic]
    if not settings.openai_api_key:
        return []

    prompt = {
        "role": "system",
        "content": (
            "You are a career-news assistant. Return strict JSON array only. "
            "Each item must have: title, source, description, url. "
            "Generate 8 concise, useful tech/career trend items for a student. "
            "If a real URL is unknown, use https://news.ycombinator.com as fallback."
        ),
    }
    user_msg = {
        "role": "user",
        "content": json.dumps({"goal": goal, "preferred_topics": topics}),
    }

    try:
        with httpx.Client(timeout=20) as client:
            resp = client.post(
                "https://api.openai.com/v1/chat/completions",
                headers={
                    "Authorization": f"Bearer {settings.openai_api_key}",
                    "Content-Type": "application/json",
                },
                json={"model": settings.openai_model, "messages": [prompt, user_msg], "temperature": 0.3},
            )
            resp.raise_for_status()
            content = resp.json()["choices"][0]["message"]["content"]

        parsed = json.loads(content)
        if not isinstance(parsed, list):
            return []

        articles = []
        for item in parsed[:12]:
            if not isinstance(item, dict):
                continue
            articles.append(
                {
                    "title": item.get("title") or "Tech career update",
                    "url": item.get("url") or "https://news.ycombinator.com",
                    "source": item.get("source") or "AI Curated",
                    "description": item.get("description") or "",
                }
            )
        return articles
    except Exception:
        return []
