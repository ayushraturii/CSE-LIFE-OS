import json
import httpx

from utils.config import get_settings


def _template_plan(user_name: str, current_level: str, target_company: str, duration_months: int) -> dict:
    weeks = duration_months * 4
    company = (target_company or "").lower()
    is_product_big_tech = any(x in company for x in ["google", "meta", "amazon", "microsoft", "apple"])
    is_service = any(x in company for x in ["tcs", "infosys", "wipro", "accenture", "cognizant"])
    is_startup = any(x in company for x in ["startup", "flipkart", "swiggy", "zomato", "razorpay"])
    weekly_plan = []
    for i in range(1, weeks + 1):
        if is_product_big_tech:
            if i <= 6:
                focus = "Google-style DSA Depth"
                tasks = ["2 medium + 1 hard problem/day", "Graphs + DP master set", "Timed mock every Sunday"]
            elif i <= 12:
                focus = "Core CS + Problem Solving"
                tasks = ["OS/DBMS/CN revision", "Explain tradeoffs verbally", "Low-level design drills"]
            else:
                focus = "Interview Simulation Sprint"
                tasks = ["2 mock interviews/week", "Behavioral STAR stories", "System design whiteboard practice"]
        elif is_service:
            if i <= 6:
                focus = "Aptitude + Coding Fundamentals"
                tasks = ["Quant/logic daily practice", "Easy-medium coding set", "OA speed drills"]
            elif i <= 12:
                focus = "CS Fundamentals + Communication"
                tasks = ["DBMS/OS/CN basics", "Project explanation practice", "HR interview Q&A"]
            else:
                focus = "Company-specific Interview Prep"
                tasks = ["Past interview sets", "Mock group discussion", "Resume refinement"]
        elif is_startup:
            if i <= 6:
                focus = "Build + Ship Full-stack"
                tasks = ["Ship one feature/week", "Write tests and docs", "Deploy + monitor"]
            elif i <= 12:
                focus = "Backend + Scalability"
                tasks = ["Caching/queues/retries", "API perf profiling", "Schema + indexing"]
            else:
                focus = "Ownership Interview Readiness"
                tasks = ["Product thinking cases", "Debugging interviews", "Impact-focused project storytelling"]
        else:
            if i <= 4:
                focus = "DSA Foundations"
                tasks = ["Arrays + Strings", "Complexity drills", "2 coding problems/day"]
            elif i <= 8:
                focus = "Intermediate DSA"
                tasks = ["Trees + Graphs", "Recursion + DP", "Mock OA every weekend"]
            elif i <= 16:
                focus = "Projects + System Design Basics"
                tasks = ["Build full-stack project", "Add tests + docs", "APIs + caching"]
            else:
                focus = "Interview Preparation"
                tasks = ["Behavioral answers", "LLD/HLD basics", "Daily interview sets"]
        weekly_plan.append({"week": i, "focus": focus, "tasks": tasks})

    return {
        "title": f"{duration_months}-Month Plan for {target_company}",
        "student": user_name,
        "current_level": current_level,
        "weekly_plan": weekly_plan,
    }


def generate_roadmap(user_name: str, current_level: str, target_company: str, duration_months: int) -> dict:
    settings = get_settings()
    fallback = _template_plan(user_name, current_level, target_company, duration_months)

    if not settings.openai_api_key:
        return fallback

    prompt = (
        "Return strict JSON: title, student, current_level, weekly_plan(week, focus, tasks). "
        "Make the plan style specific to target_company interview pattern. "
        "For Google/Meta prioritize deep DSA + strong CS fundamentals + mocks. "
        "For service companies prioritize aptitude + coding fundamentals + communication. "
        "For startups prioritize projects, shipping velocity, backend ownership."
    )
    user_prompt = {
        "user_name": user_name,
        "current_level": current_level,
        "target_company": target_company,
        "duration_months": duration_months,
    }

    try:
        with httpx.Client(timeout=30) as client:
            resp = client.post(
                "https://api.openai.com/v1/chat/completions",
                headers={"Authorization": f"Bearer {settings.openai_api_key}"},
                json={
                    "model": settings.openai_model,
                    "messages": [
                        {"role": "system", "content": prompt},
                        {"role": "user", "content": json.dumps(user_prompt)},
                    ],
                    "response_format": {"type": "json_object"},
                    "temperature": 0.2,
                },
            )
            resp.raise_for_status()
            data = resp.json()
            parsed = json.loads(data["choices"][0]["message"]["content"])
            return parsed if "weekly_plan" in parsed else fallback
    except Exception:
        return fallback
