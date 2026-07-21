from datetime import datetime, timezone
import re
from urllib.parse import urlparse

import httpx
from fastapi import APIRouter, Depends

from database.mongo import get_db
from services.dependencies import get_current_user

router = APIRouter()


def _extract_username(raw: str | None, platform: str) -> str:
    if not raw:
        return ""
    value = raw.strip().strip("/")
    if not value:
        return ""

    if value.startswith("http://") or value.startswith("https://"):
        try:
            parsed = urlparse(value)
            parts = [p for p in parsed.path.split("/") if p]
            if platform == "github":
                if parts:
                    return parts[0].lstrip("@")
            if platform == "leetcode":
                # /u/<username>/ or /<username>/
                if len(parts) >= 2 and parts[0].lower() == "u":
                    return parts[1]
                if parts:
                    return parts[0]
        except Exception:
            pass

    # Fallback: plain username or @username
    return re.sub(r"^@", "", value)


@router.post("/github/sync")
def sync_github(user: dict = Depends(get_current_user)):
    db = get_db()
    username = _extract_username(user.get("github_username"), "github")
    if not username:
        return {"message": "Set GitHub profile link/username in settings first", "events": []}

    events = []
    profile = {}
    top_repos = []
    try:
        headers = {"Accept": "application/vnd.github+json", "User-Agent": "ai-assistant-integrations"}
        profile_resp = httpx.get(f"https://api.github.com/users/{username}", headers=headers, timeout=12)
        repos_resp = httpx.get(
            f"https://api.github.com/users/{username}/repos?sort=updated&per_page=100",
            headers=headers,
            timeout=12,
        )
        events_resp = httpx.get(f"https://api.github.com/users/{username}/events/public", headers=headers, timeout=12)

        if profile_resp.is_success:
            p = profile_resp.json()
            profile = {
                "username": p.get("login"),
                "name": p.get("name") or p.get("login"),
                "avatar_url": p.get("avatar_url"),
                "profile_url": p.get("html_url"),
                "bio": p.get("bio"),
                "followers": p.get("followers", 0),
                "following": p.get("following", 0),
                "public_repos": p.get("public_repos", 0),
                "updated_at": datetime.now(timezone.utc),
            }

        if repos_resp.is_success:
            repos = repos_resp.json()
            repos_sorted = sorted(
                repos,
                key=lambda r: (r.get("stargazers_count", 0), r.get("forks_count", 0), r.get("watchers_count", 0)),
                reverse=True,
            )
            for repo in repos_sorted[:6]:
                top_repos.append(
                    {
                        "name": repo.get("name"),
                        "full_name": repo.get("full_name"),
                        "url": repo.get("html_url"),
                        "stars": repo.get("stargazers_count", 0),
                        "forks": repo.get("forks_count", 0),
                        "language": repo.get("language"),
                        "updated_at": repo.get("updated_at"),
                    }
                )

        if events_resp.is_success:
            for item in events_resp.json()[:20]:
                events.append(
                    {
                        "user_id": user["id"],
                        "source": "github",
                        "event_type": item.get("type"),
                        "repo": (item.get("repo") or {}).get("name"),
                        "created_at": item.get("created_at"),
                        "fetched_at": datetime.now(timezone.utc),
                    }
                )
    except Exception:
        events = []

    if profile:
        db.github_profiles.update_one({"user_id": user["id"]}, {"$set": {"user_id": user["id"], **profile}}, upsert=True)

    if top_repos:
        db.github_top_repos.update_one(
            {"user_id": user["id"]},
            {"$set": {"user_id": user["id"], "repos": top_repos, "updated_at": datetime.now(timezone.utc)}},
            upsert=True,
        )

    if events:
        db.github_activity.insert_many(events)
    return {
        "message": "GitHub sync complete",
        "events_count": len(events),
        "profile": profile,
        "top_repositories": top_repos,
    }


@router.post("/leetcode/sync")
def sync_leetcode(user: dict = Depends(get_current_user)):
    db = get_db()
    username = _extract_username(user.get("leetcode_username"), "leetcode")
    if not username:
        return {"message": "Set LeetCode profile link/username in settings first", "profile": None}

    now = datetime.now(timezone.utc)

    profile = {
        "username": username,
        "name": username,
        "avatar_url": "",
        "profile_url": f"https://leetcode.com/u/{username}/",
        "ranking": None,
        "reputation": None,
        "problems_solved": 0,
        "difficulty_breakdown": {"easy": 0, "medium": 0, "hard": 0},
        "updated_at": now,
    }

    query = """
    query userPublicProfileAndStats($username: String!) {
      matchedUser(username: $username) {
        username
        profile {
          realName
          userAvatar
          ranking
          reputation
        }
        submitStatsGlobal {
          acSubmissionNum {
            difficulty
            count
          }
        }
      }
    }
    """

    try:
        resp = httpx.post(
            "https://leetcode.com/graphql",
            json={"query": query, "variables": {"username": username}},
            headers={"Content-Type": "application/json", "Referer": "https://leetcode.com"},
            timeout=15,
        )
        if resp.is_success:
            data = resp.json()
            matched = ((data.get("data") or {}).get("matchedUser")) or {}
            prof = matched.get("profile") or {}
            ac = ((matched.get("submitStatsGlobal") or {}).get("acSubmissionNum")) or []

            easy = medium = hard = total = 0
            for row in ac:
                difficulty = (row.get("difficulty") or "").lower()
                count = int(row.get("count") or 0)
                if difficulty == "easy":
                    easy = count
                elif difficulty == "medium":
                    medium = count
                elif difficulty == "hard":
                    hard = count
                elif difficulty == "all":
                    total = count
            if not total:
                total = easy + medium + hard

            profile = {
                "username": matched.get("username") or username,
                "name": prof.get("realName") or matched.get("username") or username,
                "avatar_url": prof.get("userAvatar") or "",
                "profile_url": f"https://leetcode.com/u/{matched.get('username') or username}/",
                "ranking": prof.get("ranking"),
                "reputation": prof.get("reputation"),
                "problems_solved": total,
                "difficulty_breakdown": {"easy": easy, "medium": medium, "hard": hard},
                "updated_at": now,
            }
    except Exception:
        pass

    db.leetcode_profiles.update_one({"user_id": user["id"]}, {"$set": {"user_id": user["id"], **profile}}, upsert=True)
    db.leetcode_activity.insert_one(
        {
            "user_id": user["id"],
            "source": "leetcode",
            "problems_solved": profile["problems_solved"],
            "difficulty_breakdown": profile["difficulty_breakdown"],
            "date": str(now)[:10],
            "fetched_at": now,
        }
    )
    return {"message": "LeetCode sync complete", "profile": profile}


@router.get("/overview")
def overview(user: dict = Depends(get_current_user)):
    db = get_db()
    gh_profile = db.github_profiles.find_one({"user_id": user["id"]}) or {}
    gh_repos = db.github_top_repos.find_one({"user_id": user["id"]}) or {}
    lc_profile = db.leetcode_profiles.find_one({"user_id": user["id"]}) or {}

    gh_profile.pop("_id", None)
    gh_repos.pop("_id", None)
    lc_profile.pop("_id", None)

    return {
        "github": {
            "profile": gh_profile if gh_profile else None,
            "top_repositories": gh_repos.get("repos", []),
        },
        "leetcode": {
            "profile": lc_profile if lc_profile else None,
        },
    }


@router.get("/coding-heatmap")
def coding_heatmap(user: dict = Depends(get_current_user)):
    db = get_db()
    gh = list(db.github_activity.find({"user_id": user["id"]}).limit(120))
    lc = list(db.leetcode_activity.find({"user_id": user["id"]}).limit(120))
    for item in gh:
        item["id"] = str(item.pop("_id"))
        if item.get("fetched_at") is not None:
            item["fetched_at"] = str(item["fetched_at"])
    for item in lc:
        item["id"] = str(item.pop("_id"))
        if item.get("fetched_at") is not None:
            item["fetched_at"] = str(item["fetched_at"])
    return {
        "github_events": len(gh),
        "leetcode_entries": len(lc),
        "latest_github": gh[:15],
        "latest_leetcode": lc[:15],
    }
