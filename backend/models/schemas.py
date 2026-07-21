from datetime import datetime
from pydantic import BaseModel, EmailStr, Field


class RegisterRequest(BaseModel):
    name: str
    email: EmailStr
    password: str = Field(min_length=6)
    goal: str = ""
    semester: str = ""
    timezone: str = "Asia/Kolkata"


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class AuthResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: dict


class TaskCreate(BaseModel):
    title: str
    description: str = ""
    due_date: datetime | None = None
    priority: str = "medium"
    tags: list[str] = []


class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: str | None = None
    due_date: datetime | None = None
    priority: str | None = None
    tags: list[str] | None = None


class ChatRequest(BaseModel):
    message: str


class RoadmapRequest(BaseModel):
    target_company: str
    duration_months: int = 6
    current_level: str = "3rd year CSE"


class BurnoutPredictRequest(BaseModel):
    time_spent: float
    tasks_completed: int
    tasks_skipped: int
    inactive_days: int
    stress_level: int


class UserPreferenceUpdate(BaseModel):
    timezone: str | None = None
    preferred_topics: list[str] | None = None
    daily_study_hours: int | None = None
    notification_channel: str | None = None
    theme: str | None = None
    github_username: str | None = None
    leetcode_username: str | None = None


class HabitCreate(BaseModel):
    title: str
    frequency: str = "daily"
    target_count: int = 1


class HabitUpdate(BaseModel):
    title: str | None = None
    frequency: str | None = None
    target_count: int | None = None
    active: bool | None = None


class ActivityStartRequest(BaseModel):
    task_id: str | None = None
    topic: str = ""
    pomodoro_minutes: int = 25


class ActivityStopRequest(BaseModel):
    session_id: str
    interruptions: int = 0
    notes: str = ""


class CourseCreate(BaseModel):
    name: str
    code: str = ""
    semester: str = ""


class SyllabusParseRequest(BaseModel):
    course_id: str
    raw_text: str


class PlannerGenerateRequest(BaseModel):
    date: str | None = None
    hours_budget: int | None = None


class NotificationCreate(BaseModel):
    title: str
    message: str
    channel: str = "in_app"
    schedule_at: datetime | None = None


class ResourceMarkRequest(BaseModel):
    link: str
    title: str
    source: str = "manual"
