from __future__ import annotations

from collections import defaultdict


RESOURCE_BANK = {
    "dsa": [
        {
            "title": "Striver A2Z DSA Sheet",
            "provider": "Striver",
            "type": "playlist",
            "link": "https://takeuforward.org/strivers-a2z-dsa-course/strivers-a2z-dsa-course-sheet-2/",
        },
        {
            "title": "Striver DSA YouTube Playlist",
            "provider": "take U forward",
            "type": "video",
            "link": "https://www.youtube.com/playlist?list=PLgUwDviBIf0rGEWe64KWas0Nryn7SCRWw",
            "embed": "https://www.youtube.com/embed/videoseries?list=PLgUwDviBIf0rGEWe64KWas0Nryn7SCRWw",
        },
        {
            "title": "NeetCode Roadmap",
            "provider": "NeetCode",
            "type": "notes",
            "link": "https://neetcode.io/roadmap",
        },
    ],
    "dynamic programming": [
        {
            "title": "Striver Dynamic Programming Series",
            "provider": "take U forward",
            "type": "playlist",
            "link": "https://takeuforward.org/dynamic-programming/striver-dp-series-dynamic-programming-problems/",
        },
        {
            "title": "Aditya Verma DP Playlist",
            "provider": "Aditya Verma",
            "type": "video",
            "link": "https://www.youtube.com/playlist?list=PL_z_8CaSLPWekqhdCPmFohncHwz8TY2Go",
            "embed": "https://www.youtube.com/embed/videoseries?list=PL_z_8CaSLPWekqhdCPmFohncHwz8TY2Go",
        },
    ],
    "graphs": [
        {
            "title": "Striver Graph Series",
            "provider": "take U forward",
            "type": "playlist",
            "link": "https://takeuforward.org/graph/striver-graph-series-top-graph-interview-questions/",
        },
        {
            "title": "William Fiset Graph Theory",
            "provider": "William Fiset",
            "type": "video",
            "link": "https://www.youtube.com/playlist?list=PLDV1Zeh2NRsD06x59fxczdWLhDDszUHKt",
            "embed": "https://www.youtube.com/embed/videoseries?list=PLDV1Zeh2NRsD06x59fxczdWLhDDszUHKt",
        },
    ],
    "system design": [
        {
            "title": "System Design Primer",
            "provider": "GitHub",
            "type": "notes",
            "link": "https://github.com/donnemartin/system-design-primer",
        },
        {
            "title": "Gaurav Sen System Design",
            "provider": "Gaurav Sen",
            "type": "video",
            "link": "https://www.youtube.com/playlist?list=PLMCXHnjXnTnvo6alSjVkgxV-VH6EPyvoX",
            "embed": "https://www.youtube.com/embed/videoseries?list=PLMCXHnjXnTnvo6alSjVkgxV-VH6EPyvoX",
        },
    ],
    "os": [
        {
            "title": "Gate Smashers OS",
            "provider": "Gate Smashers",
            "type": "playlist",
            "link": "https://www.youtube.com/playlist?list=PLxCzCOWd7aiFM9Lj5G9G_76adtyb4ef7i",
            "embed": "https://www.youtube.com/embed/videoseries?list=PLxCzCOWd7aiFM9Lj5G9G_76adtyb4ef7i",
        },
    ],
}

KEYWORDS = {
    "dsa": ["dsa", "array", "string", "tree", "binary", "recursion"],
    "dynamic programming": ["dp", "dynamic programming"],
    "graphs": ["graph", "bfs", "dfs", "shortest path"],
    "system design": ["system design", "hld", "lld", "scalable"],
    "os": ["os", "operating system", "process", "thread"],
}


def infer_topics_from_plan(plan_items: list[dict], preferred_topics: list[str]) -> list[str]:
    text_blob = " ".join([str(item.get("title", "")).lower() for item in plan_items])
    topic_hits = []
    for topic, words in KEYWORDS.items():
        if any(word in text_blob for word in words):
            topic_hits.append(topic)

    for pref in preferred_topics or []:
        pref_l = pref.lower().strip()
        for topic in RESOURCE_BANK:
            if topic in pref_l and topic not in topic_hits:
                topic_hits.append(topic)

    return topic_hits or ["dsa"]


def build_resources(plan_items: list[dict], preferred_topics: list[str]) -> list[dict]:
    topics = infer_topics_from_plan(plan_items, preferred_topics)
    resources = []
    seen = set()
    for topic in topics:
        for item in RESOURCE_BANK.get(topic, []):
            key = item["link"]
            if key in seen:
                continue
            seen.add(key)
            resources.append({**item, "topic": topic})

    return resources[:12]


def summarize_resource_completion(logs: list[dict]) -> dict:
    by_topic = defaultdict(int)
    for log in logs:
        by_topic[log.get("topic", "general")] += 1
    return dict(by_topic)
