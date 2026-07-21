from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.routes import (
    activity,
    admin,
    ai_chat,
    analytics,
    auth,
    burnout,
    courses,
    habits,
    integrations,
    journey,
    news,
    notifications,
    orchestration,
    planner,
    roadmap,
    resources,
    tasks,
    users,
)
from database.mongo import init_db

app = FastAPI(title="Intelligent Career Companion API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup_event() -> None:
    init_db()


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(users.router, prefix="/api/users", tags=["users"])
app.include_router(tasks.router, prefix="/api/tasks", tags=["tasks"])
app.include_router(habits.router, prefix="/api/habits", tags=["habits"])
app.include_router(activity.router, prefix="/api/activity", tags=["activity"])
app.include_router(courses.router, prefix="/api/courses", tags=["courses"])
app.include_router(roadmap.router, prefix="/api/roadmap", tags=["roadmap"])
app.include_router(planner.router, prefix="/api/plans", tags=["planner"])
app.include_router(ai_chat.router, prefix="/api/ai", tags=["ai"])
app.include_router(analytics.router, prefix="/api/analytics", tags=["analytics"])
app.include_router(integrations.router, prefix="/api/integrations", tags=["integrations"])
app.include_router(notifications.router, prefix="/api/notifications", tags=["notifications"])
app.include_router(journey.router, prefix="/api/journey", tags=["journey"])
app.include_router(resources.router, prefix="/api/resources", tags=["resources"])
app.include_router(burnout.router, prefix="/api/burnout", tags=["burnout"])
app.include_router(news.router, prefix="/api/news", tags=["news"])
app.include_router(admin.router, prefix="/api/admin", tags=["admin"])
app.include_router(orchestration.router, prefix="/api/orchestration", tags=["orchestration"])
