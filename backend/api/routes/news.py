import httpx
from fastapi import APIRouter, Depends

from services.ai_service.news_query import build_news_query, generate_news_with_ai
from services.dependencies import get_current_user
from services.personalized_news import build_personalized_news
from database.mongo import get_db
from utils.config import get_settings

router = APIRouter()


@router.get("")
async def get_news(user: dict = Depends(get_current_user)):
    db = get_db()
    today_plan = db.plans.find_one({"user_id": user["id"]}, sort=[("created_at", -1)])
    recent_chats = list(db.ai_chats.find({"user_id": user["id"]}).sort("created_at", -1).limit(8))

    personalized = build_personalized_news(
        goal=user.get("goal", ""),
        preferred_topics=user.get("preferred_topics", []),
        plan_items=(today_plan or {}).get("items", []),
        recent_chats=list(reversed(recent_chats)),
    )

    # Primary mode: profile-driven curated feed (no dependency on external news API).
    if personalized.get("articles"):
        return {
            **personalized,
            "query_used": "profile+plan+chat-context",
        }

    settings = get_settings()
    query = build_news_query(goal=user.get("goal", ""), preferred_topics=user.get("preferred_topics", []))
    if not settings.news_api_key:
        ai_articles = generate_news_with_ai(
            goal=user.get("goal", ""),
            preferred_topics=user.get("preferred_topics", []),
        )
        if ai_articles:
            return {
                "articles": ai_articles,
                "query_used": query,
                "source_mode": "openai-curated",
            }
        return {
            "articles": [
                {
                    "title": "Add NEWS_API_KEY to backend/.env for live feed",
                    "url": "https://newsdata.io",
                    "source": "System",
                    "description": "Fallback card shown because NEWS_API_KEY is missing.",
                }
            ],
            "query_used": query,
            "source_mode": "fallback",
        }

    url = "https://newsdata.io/api/1/latest"
    params = {
        "apikey": settings.news_api_key,
        "q": query,
        "language": "en",
        "size": 12,
    }

    try:
        async with httpx.AsyncClient(timeout=15) as client:
            response = await client.get(url, params=params)
            response.raise_for_status()
            data = response.json()
    except Exception:
        ai_articles = generate_news_with_ai(
            goal=user.get("goal", ""),
            preferred_topics=user.get("preferred_topics", []),
        )
        return {"articles": ai_articles, "query_used": query, "source_mode": "openai-curated"}

    articles = []
    for item in data.get("results", []):
        articles.append(
            {
                "title": item.get("title"),
                "url": item.get("url"),
                "source": item.get("source_name"),
                "description": item.get("description"),
            }
        )

    if not articles:
        ai_articles = generate_news_with_ai(
            goal=user.get("goal", ""),
            preferred_topics=user.get("preferred_topics", []),
        )
        return {"articles": ai_articles, "query_used": query, "source_mode": "openai-curated"}

    return {"articles": articles, "query_used": query, "source_mode": "newsdata"}
