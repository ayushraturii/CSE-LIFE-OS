# Intelligent Career Companion

Event-driven full-stack project with React + FastAPI + MongoDB + orchestrated automation + Burnout ML.

## Quick Start

### 1) Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python ml/train_burnout_model.py
uvicorn main:app --reload --port 8000
```

### 2) Frontend

```bash
cd frontend
npm install
copy .env.example .env
npm run dev
```

### 3) Automation Provider (choose one)

- `ORCHESTRATION_PROVIDER=n8n` and import JSON flows from `n8n/`
- OR `ORCHESTRATION_PROVIDER=make` and set one Make.com webhook URL

## CSE LifeOS Modules Added

- Auth + User preferences
- Tasks + Habits + Activity Logger
- Courses + Syllabus topic parser
- Daily/Weekly Planner
- AI Chat + AI-personalized News query
- Integrations (GitHub/LeetCode sync stubs)
- Notifications + Admin snapshot
- Analytics (ProgressPipe, consistency, coding heatmap)

## Required Keys / URLs

Backend `.env`:
- `MONGODB_URI`
- `JWT_SECRET`
- `OPENAI_API_KEY`
- `NEWS_API_KEY`
- `ORCHESTRATION_PROVIDER` (`n8n` or `make`)
- `N8N_BASE_URL` (if `n8n`)
- `MAKE_WEBHOOK_URL` (if `make`)

Frontend `.env`:
- `VITE_API_BASE_URL`
