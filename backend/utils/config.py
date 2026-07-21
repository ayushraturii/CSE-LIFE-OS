import os
from functools import lru_cache
from pathlib import Path
from dotenv import load_dotenv

# Always load backend/.env regardless of process working directory.
ENV_PATH = Path(__file__).resolve().parents[1] / ".env"
load_dotenv(dotenv_path=ENV_PATH)


class Settings:
    mongodb_uri: str = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
    mongodb_db_name: str = os.getenv("MONGODB_DB_NAME", "ai_assistant")
    jwt_secret: str = os.getenv("JWT_SECRET", "change_me")
    jwt_algorithm: str = os.getenv("JWT_ALGORITHM", "HS256")
    jwt_expires_minutes: int = int(os.getenv("JWT_EXPIRES_MINUTES", "10080"))
    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    openai_model: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    news_api_key: str = os.getenv("NEWS_API_KEY", "")

    # Single orchestration flow: choose one provider at runtime.
    orchestration_provider: str = os.getenv("ORCHESTRATION_PROVIDER", "n8n").lower()
    n8n_base_url: str = os.getenv("N8N_BASE_URL", "http://localhost:5678/webhook")
    make_webhook_url: str = os.getenv("MAKE_WEBHOOK_URL", "")

    backend_base_url: str = os.getenv("BACKEND_BASE_URL", "http://localhost:8000")
    internal_event_token: str = os.getenv("INTERNAL_EVENT_TOKEN", "change_internal_event_token")


@lru_cache
def get_settings() -> Settings:
    return Settings()
