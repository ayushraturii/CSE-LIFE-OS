# CSE LifeOS — Your Personal Academic & Career OS

CSE LifeOS is a full-stack academic productivity and placement-preparation platform built for Computer Science students. It brings syllabus organization, task and habit tracking, study planning, career roadmaps, AI-assisted guidance, coding activity summaries, and workflow automation into one workspace.

The goal is simple: help students connect **what they need to learn**, **what they plan to do**, and **what they actually complete**—then make that progress visible and actionable.

---

## Motivation

Engineering students often manage academics, coding practice, projects, and placement preparation across disconnected tools. A to-do list can track tasks, but it does not understand a student's syllabus, target role, study activity, or preparation progress.

CSE LifeOS brings these pieces together. A student can structure a course syllabus, turn pending work into a daily plan, track focused study sessions and habits, discover relevant learning resources, and view academic and coding activity from a single dashboard. AI and automation modules add contextual guidance and scheduled workflows.

## What the platform does

- **Organizes academic work:** manage courses, syllabus topics, tasks, priorities, and due dates.
- **Plans study sessions:** generate daily plans using pending tasks, syllabus topics, and active habits.
- **Builds career roadmaps:** generate a company-oriented weekly preparation plan based on the student's current level and target company.
- **Tracks execution:** log study sessions, interruptions, focus scores, habit streaks, and task completion.
- **Makes progress visible:** monitor completion rate, activity trends, habit consistency, a 14-day ProgressPipe, and coding-platform summaries.
- **Provides contextual AI guidance:** give the assistant recent task, activity, chat, and burnout context to make its responses more relevant.
- **Connects learning resources:** recommend curated playlists, videos, and notes based on study topics, and let students mark resources complete.
- **Automates events:** connect backend events and scheduled workflows through n8n, with Make.com available as an alternate orchestration provider.

## How it works

At a high level, the application follows this flow:

```mermaid
flowchart TD
    U[Student] --> UI[React + Vite Frontend]
    UI --> API[FastAPI REST API]
    API --> AUTH[JWT Authentication]
    AUTH --> SVC[Application Services]
    SVC <--> DB[(MongoDB)]
    SVC --> ML[Burnout Prediction]
    SVC --> LLM[OpenAI API]
    SVC <--> ORCH[n8n / Make.com]
    ORCH <--> API
    UI --> DASH[Dashboard and Analytics]
    DB --> DASH
```

### AI assistant request flow

1. The frontend sends a student's message to `POST /api/ai/chat`.
2. The backend gathers recent tasks, activity logs, recent conversations, the student's goal, and the latest stored burnout result.
3. The backend forwards this context to the configured orchestration provider. In the n8n workflow, a prompt is assembled and sent to Gemini.
4. If orchestration does not return a usable response, the backend attempts its direct OpenAI chat-completion fallback.
5. The response, request context, and response source are stored in MongoDB chat history and returned to the frontend.

### Daily planning flow

1. The planner loads pending tasks, active habits, and parsed syllabus topics.
2. It selects a limited number of items and assigns one-hour time blocks beginning at 07:00.
3. The generated plan is stored in MongoDB and displayed on the Planner page and Dashboard.
4. The Journey Road and resource modules use the student's stored progress and plan items to present milestones and relevant study material.

## Core modules

### 1. Dashboard and Journey Road

The dashboard brings together the student's current status:

- task completion rate, latest burnout prediction, and high-priority pending tasks;
- a **Journey Road** with milestones for profile setup, syllabus structuring, planning, task execution, habits, and interview readiness;
- today's plan blocks and the latest AI guidance;
- curated learning resources with embedded playlists where available;
- **ProgressPipe**, a 14-day visual summary of task completion progress.

Journey milestones are computed from stored activity and completion data. Each milestone is marked as `done`, `in_progress`, or `locked`, with a suggested next action.

### 2. Tasks and habits

The task module supports creating, editing, filtering, completing, and deleting tasks. Tasks can include descriptions, priorities, due dates, and tags. Completing a task also records an activity event and emits a task-completed orchestration event.

The habit module supports daily habit creation, marking a habit complete, tracking its streak, and storing dated check-ins. Habit logs feed the habit-consistency analytics.

### 3. Courses and syllabus structuring

Students can create courses and paste syllabus text. The current parser:

- splits the supplied text into non-empty lines;
- converts each line into an ordered topic;
- assigns an easy, medium, or hard label using keyword rules;
- assigns an estimated effort of 2, 4, or 6 hours for easy, medium, or hard topics, respectively.

The structured topics are saved in MongoDB and can be reused by the planner. This is currently a **text-based heuristic parser**, not a PDF/OCR or semantic syllabus extraction pipeline.

### 4. Daily and weekly planner

The planner combines:
- up to four pending tasks, ordered by priority and creation time;
- up to two syllabus topics for focused practice;
- up to two active habits.

It creates structured plan blocks containing a time slot, title, type, and priority. Users can generate a plan manually, view today's plan, and review recent weekly plans.

The current scheduler is deterministic and rule-based. It provides a transparent baseline rather than an optimization-based or machine-learning scheduling algorithm.

### 5. Career roadmap generator

Students provide a current preparation level, target company, and roadmap duration. The generator returns a weekly plan with focus areas and actionable tasks.

When an OpenAI API key is configured, the backend requests a structured JSON roadmap. If the API is unavailable or no key is configured, a built-in template generates a fallback plan. The template has different preparation tracks for product-oriented companies, service-based companies, startups, and general interview preparation.

Generated weekly roadmap tasks are also added to the student's task list.

### 6. Activity logger

The Activity Logger records study sessions with a topic and optional Pomodoro duration. On stopping a session, the backend calculates:

- session duration in minutes;
- the number of interruptions;
- a focus score derived from interruptions and session length;
- optional session notes.

These records contribute to activity trends and the context provided to the AI assistant.

### 7. Analytics and ProgressPipe

The analytics APIs provide:
- total, completed, and pending task counts;
- task completion rate;
- study time over the previous seven days;
- 14-day activity trends;
- habit check-ins and streak summaries;
- the ProgressPipe daily completion/workload series;
- GitHub and LeetCode profile/activity summaries.

### 8. Burnout-risk prediction

The burnout endpoint accepts five input features:

| Feature | Meaning |
|---|---|
| `time_spent` | Recorded study time |
| `tasks_completed` | Number of completed tasks |
| `tasks_skipped` | Number of skipped tasks |
| `inactive_days` | Inactive-day count |
| `stress_level` | Input stress level |

The current training script builds a 400-row **synthetic dataset** using rule-generated HIGH/LOW labels and trains a scikit-learn `RandomForestClassifier`. Inference returns a predicted category and the model's maximum class probability, which is stored with the input features.

**Important:** this is an experimental project signal, not a clinically validated burnout assessment. The reported confidence is the model's class probability, not a guarantee of prediction correctness. The model artifact is generated locally and is not committed to the repository.

### 9. Contextual AI assistant

The assistant uses a student's goal and recent application context, including tasks, activity, chat history, and the latest burnout category. It supports persistent chat history and has a direct OpenAI fallback when the orchestration response is unavailable.

The backend defaults to the `gpt-4o-mini` model for its direct OpenAI chat-completion calls; this can be changed through configuration. The included n8n AI workflow uses Google's Gemini 2.5 Flash node.

### 10. Personalized learning resources and news feed

The resource module maps detected study topics to a curated resource bank covering areas such as DSA, dynamic programming, graphs, system design, and operating systems. Resources can include notes, playlists, and embeddable videos. Completion is saved in a study-resource log.

The News Feed first builds a curated set of links from the student's goals, preferred topics, plan items, and recent chat messages. The backend also contains optional NewsData and OpenAI-powered fallback paths. The curated feed should not be confused with a guaranteed real-time news feed.

### 11. GitHub and LeetCode integrations

Students can save profile names or links in Settings and trigger synchronization.

- **GitHub:** retrieves public profile details, public repositories, and public events using the GitHub REST API. A repository summary is ranked using stars, forks, and watchers.
- **LeetCode:** queries public profile/statistics data through the LeetCode GraphQL endpoint and stores the profile summary and problem difficulty breakdown.

The Integrations and Analytics pages display the retrieved summaries. These are lightweight public-profile integrations, not OAuth-based access to private activity. LeetCode's public endpoint is not a stable, versioned integration contract.

## Technology stack

| Layer | Technologies |
|---|---|
| Frontend | React 18, Vite 6, React Router 6, CSS |
| Backend | Python, FastAPI, Pydantic, Uvicorn |
| Database | MongoDB, PyMongo |
| Authentication | JWT (`python-jose`), password hashing with Passlib |
| AI | OpenAI Chat Completions API, Google Gemini through n8n |
| Machine Learning | scikit-learn Random Forest, Pandas, NumPy, Joblib |
| Automation | n8n; optional Make.com webhook provider |
| External APIs | GitHub REST API, LeetCode GraphQL, optional NewsData API |

## Repository structure

```text
CSE-LIFE-OS/
├── backend/
│   ├── api/routes/              # FastAPI route modules
│   ├── database/                # MongoDB connection and indexes
│   ├── ml/                      # Burnout dataset and model training script
│   ├── models/                  # Pydantic request/response schemas
│   ├── scripts/                 # Seed-data helper
│   ├── services/                # AI, auth, ML, planning, resources, integrations
│   ├── utils/                   # Environment configuration
│   ├── main.py                  # FastAPI application entry point
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── context/
│   │   ├── pages/               # Dashboard, Tasks, Planner, Analytics, etc.
│   │   ├── services/            # API client and endpoint wrappers
│   │   └── styles/
│   └── package.json
├── docs/
│   ├── API_EXAMPLES.md
│   └── ARCHITECTURE.md
├── n8n/
│   ├── workflow_*.json          # Eight workflow definitions
│   └── README.md
├── methodology_ieee.md
└── report.md
```

## Getting started

### Prerequisites

- Python 3.10 or later
- Node.js and npm
- MongoDB local instance or MongoDB Atlas connection string
- Optional: OpenAI API key, n8n instance, Gemini credentials, Make.com webhook, and NewsData API key

### 1. Clone the repository

```bash
git clone https://github.com/ayushraturii/CSE-LIFE-OS.git
cd CSE-LIFE-OS
```

### 2. Configure and run the backend

```bash
cd backend
python -m venv .venv
```

Activate the virtual environment:

**Windows PowerShell**
```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**
```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a file named `backend/.env`. The repository currently does not include a backend `.env.example`, so add the variables you need manually:

```env
MONGODB_URI=mongodb://localhost:27017
MONGODB_DB_NAME=cse_lifeos

# Use a long, random value outside local development
JWT_SECRET=replace_with_a_secure_secret
JWT_ALGORITHM=HS256
JWT_EXPIRES_MINUTES=10080

OPENAI_API_KEY=
OPENAI_MODEL=gpt-4o-mini

# Optional external news provider
NEWS_API_KEY=

# n8n is the default orchestration provider
ORCHESTRATION_PROVIDER=n8n
N8N_BASE_URL=http://localhost:5678/webhook

# Set this when using Make.com instead of n8n
MAKE_WEBHOOK_URL=

BACKEND_BASE_URL=http://localhost:8000
INTERNAL_EVENT_TOKEN=replace_with_a_shared_internal_token
```

Start MongoDB, then train the burnout model to generate the local model artifact:

```bash
python ml/train_burnout_model.py
```

This creates `backend/ml/burnout_model.pkl`, which is ignored by Git. Run this command again in a fresh environment before calling the burnout prediction endpoint.

Start the API:

```bash
uvicorn main:app --reload --port 8000
```

The API health endpoint is available at `http://localhost:8000/health`. FastAPI's interactive API documentation is available at `http://localhost:8000/docs`.

### 3. Configure and run the frontend

Open a second terminal:

```bash
cd frontend
npm install
```

Create `frontend/.env` (the repository also includes `frontend/.env.example`):

```env
VITE_API_BASE_URL=http://localhost:8000
```

Start the Vite development server:

```bash
npm run dev
```

Open the local URL printed by Vite (by default, `http://localhost:5173`).

### 4. Configure automation (optional)

The backend supports one orchestration provider at a time:

**n8n**
- Set `ORCHESTRATION_PROVIDER=n8n` and configure `N8N_BASE_URL`.
- Import the JSON files listed in `n8n/README.md`.
- Configure the required MongoDB, email, and Gemini credentials for the workflows you activate.
- For workflows that call internal backend endpoints, set the same `INTERNAL_EVENT_TOKEN` in the n8n environment as in `backend/.env`.
- The AI Assistant workflow expects `user_id`, `user_name`, `goal`, `message`, and `context`, and returns a `reply` and `source`.

**Make.com**
- Set `ORCHESTRATION_PROVIDER=make`.
- Set `MAKE_WEBHOOK_URL` to the scenario webhook.
- The backend sends an event name and payload to that webhook. For AI chat, return JSON containing a `reply` or `response` field.

See [n8n/README.md](n8n/README.md) for workflow import order and detailed configuration.

## Backend API map

All application endpoints (except `/health`) are grouped under `/api` and most user-specific routes require a Bearer JWT obtained from the auth endpoints.

| Prefix | Purpose |
|---|---|
| `/api/auth` | Register and log in |
| `/api/users` | Current user and preferences |
| `/api/tasks` | Task CRUD and completion |
| `/api/habits` | Habit CRUD and check-ins |
| `/api/activity` | Study-session start, stop, and history |
| `/api/courses` | Courses and syllabus parsing |
| `/api/plans` | Daily plan generation and weekly history |
| `/api/roadmap` | Career roadmap generation |
| `/api/ai` | Context-aware chat and history |
| `/api/analytics` | Summary, trends, ProgressPipe, consistency, coding summaries |
| `/api/burnout` | Burnout model inference |
| `/api/integrations` | GitHub and LeetCode synchronization |
| `/api/resources` | Curated resources and completion history |
| `/api/news` | Personalized curated feed and fallback paths |
| `/api/notifications` | Notification records |
| `/api/journey` | Journey Road milestones |
| `/api/orchestration` | Event hooks and token-protected internal workflow endpoints |
| `/api/admin` | System overview and snapshot counts |

Example requests and payloads are available in [docs/API_EXAMPLES.md](docs/API_EXAMPLES.md).

## n8n workflow catalogue

Eight workflow definitions are included:

| Workflow | Purpose |
|---|---|
| 1. New User Onboarding | Receives a user-created webhook and returns an acknowledgement |
| 2. Task Completion | Receives a task-completed webhook and returns an acknowledgement with example productivity metrics |
| 3. Daily Planner | Scheduled planning-flow template |
| 4. Burnout Monitoring | Scheduled burnout-check and intervention-flow template |
| 5. AI Assistant | Webhook → context prompt assembly → Gemini 2.5 Flash → normalized response |
| 6. Habit Reminder | Scheduled habit/notification workflow |
| 7. Daily Plan Autogen | Scheduled calls to token-protected backend plan and notification endpoints |
| 8. Integration Sync Nightly | Scheduled call to the backend integration-sync endpoint |

The JSON files are workflow definitions, not proof that an n8n instance is configured or running. Workflows 1 and 2 are acknowledgement scaffolds; workflows 3 and 4 contain example pipeline nodes that need credential, authentication, and request-payload alignment before production use. Workflow 8 currently exercises the backend's sample sync path rather than fetching live GitHub and LeetCode data. Review each workflow and configure credentials before activating it.

## Current implementation notes

A few details are important when evaluating or extending the project:

- The daily planner and syllabus parser currently use deterministic rules and keyword heuristics; they are not ML-based schedulers or semantic document parsers.
- The burnout model is trained on synthetic, rule-labelled data. It is a prototype signal and has not been validated against a real student dataset.
- GitHub synchronization is based on public API data. LeetCode uses its public GraphQL endpoint and may need maintenance if the endpoint or response schema changes.
- The AI assistant can use n8n/Gemini or the direct OpenAI fallback, depending on configuration and availability.
- Some automation workflows are scaffolds or templates and need environment credentials and endpoint alignment before end-to-end use.
- The current automated test suite contains a health-endpoint smoke test; broader route, model, and integration tests are still needed.
- The backend currently allows all CORS origins for development. Restrict allowed origins, rotate secrets, and use production-grade credential handling before deployment.

## Future improvements

- Replace heuristic syllabus input with robust PDF parsing/OCR and structured topic extraction.
- Explore workload-aware scheduling, prioritization, and automatic plan rescheduling.
- Train and evaluate the burnout-risk model on appropriately collected, consented, and validated data; add calibration and interpretability only after evaluation.
- Build production-grade GitHub and LeetCode connectors with reliable synchronization and stronger authentication where supported.
- Complete and test all automation workflows, including real event filtering, authorization, and notification delivery.
- Add broader automated tests, deployment configuration, logging, and monitoring.

## Documentation

- [Architecture notes](docs/ARCHITECTURE.md)
- [API examples](docs/API_EXAMPLES.md)
- [n8n workflow guide](n8n/README.md)
- [Project methodology](methodology_ieee.md)
- [Project progress report](report.md)

---

CSE LifeOS is an evolving academic project. Contributions, issues, and suggestions are welcome.
