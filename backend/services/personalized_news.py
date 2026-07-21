from __future__ import annotations


NEWS_BANK = {
    "dsa": [
        {
            "title": "LeetCode Blog",
            "source": "LeetCode",
            "url": "https://leetcode.com/discuss/general-discussion",
            "description": "Interview patterns, problem strategies, and contest insights.",
            "type": "community",
        },
        {
            "title": "NeetCode YouTube",
            "source": "NeetCode",
            "url": "https://www.youtube.com/@NeetCode",
            "description": "Clean walkthroughs for interview-focused DSA problems.",
            "type": "video",
        },
    ],
    "system design": [
        {
            "title": "ByteByteGo Newsletter",
            "source": "ByteByteGo",
            "url": "https://blog.bytebytego.com/",
            "description": "System design deep dives and architecture patterns.",
            "type": "blog",
        },
        {
            "title": "Gaurav Sen YouTube",
            "source": "Gaurav Sen",
            "url": "https://www.youtube.com/@gkcs",
            "description": "Practical system design and backend concepts.",
            "type": "video",
        },
    ],
    "projects": [
        {
            "title": "freeCodeCamp Publication",
            "source": "freeCodeCamp",
            "url": "https://www.freecodecamp.org/news/",
            "description": "Project ideas, tutorials, and portfolio-building guides.",
            "type": "blog",
        },
        {
            "title": "GitHub Explore",
            "source": "GitHub",
            "url": "https://github.com/explore",
            "description": "Discover trending repos to learn by building.",
            "type": "community",
        },
    ],
    "ai/ml": [
        {
            "title": "Hugging Face Blog",
            "source": "Hugging Face",
            "url": "https://huggingface.co/blog",
            "description": "Applied AI updates and open-source model ecosystem news.",
            "type": "blog",
        },
        {
            "title": "DeepLearning.AI The Batch",
            "source": "DeepLearning.AI",
            "url": "https://www.deeplearning.ai/the-batch/",
            "description": "Weekly AI news with industry context.",
            "type": "newsletter",
        },
    ],
    "placement": [
        {
            "title": "GeeksforGeeks Interview Experiences",
            "source": "GeeksforGeeks",
            "url": "https://www.geeksforgeeks.org/company-interview-corner/",
            "description": "Recent interview experiences across top companies.",
            "type": "community",
        },
        {
            "title": "LinkedIn Jobs - Software Engineer",
            "source": "LinkedIn",
            "url": "https://www.linkedin.com/jobs/software-engineer-jobs/",
            "description": "Live hiring trends and role requirements.",
            "type": "jobs",
        },
    ],
}

KEYWORDS = {
    "dsa": ["dsa", "array", "string", "tree", "graph", "leetcode", "cp"],
    "system design": ["system design", "hld", "lld", "scalable", "architecture"],
    "projects": ["project", "portfolio", "full-stack", "app", "build"],
    "ai/ml": ["ai", "ml", "llm", "deep learning", "genai", "model"],
    "placement": ["placement", "interview", "google", "job", "oa", "resume"],
}


def _collect_text(goal: str, preferred_topics: list[str], plan_items: list[dict], recent_chats: list[dict]) -> str:
    task_titles = " ".join(str(x.get("title", "")) for x in plan_items)
    chat_messages = " ".join(str(x.get("message", "")) for x in recent_chats[-6:])
    prefs = " ".join(preferred_topics or [])
    return f"{goal} {prefs} {task_titles} {chat_messages}".lower()


def infer_news_topics(goal: str, preferred_topics: list[str], plan_items: list[dict], recent_chats: list[dict]) -> list[str]:
    text = _collect_text(goal, preferred_topics, plan_items, recent_chats)
    hits = []
    for topic, words in KEYWORDS.items():
        if any(word in text for word in words):
            hits.append(topic)
    return hits or ["placement", "dsa", "projects"]


def build_personalized_news(goal: str, preferred_topics: list[str], plan_items: list[dict], recent_chats: list[dict]) -> dict:
    topics = infer_news_topics(goal, preferred_topics, plan_items, recent_chats)
    cards = []
    seen = set()

    for topic in topics:
        for item in NEWS_BANK.get(topic, []):
            if item["url"] in seen:
                continue
            seen.add(item["url"])
            cards.append({**item, "topic": topic})

    return {
        "articles": cards[:12],
        "topics_used": topics,
        "source_mode": "personalized-curated",
    }
