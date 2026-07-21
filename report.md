# Project Progress Report

## AI-Powered Academic Assistant LifeOS: Enhancing Personalized Learning Through Intelligent Scheduling

Submitted in partial fulfilment of the requirement for the award of the degree of

**BACHELOR OF TECHNOLOGY**

in

**COMPUTER SCIENCE & ENGINEERING (AI & DS)**

Submitted by:

- **Aman Bhatt** - 2021646  
- **Ayush Raturi** - 2021672

Under the Supervision of:

**Mr. Kuldeep Nautiyal**  
Assistant Professor

Project Team ID: **MP2025AI&DS10**  
Project Progress Report No: **1**

Department of Computer Science and Engineering  
Graphic Era (Deemed to be University)  
Dehradun, Uttarakhand  
2025-26

---

## CANDIDATE'S DECLARATION

I/We hereby certify that the work presented in the project progress report entitled **"CSE LifeOS: Your Personal Academic Autopilot"** in partial fulfillment of the requirements for the award of the Degree of Bachelor of Technology in Computer Science and Engineering (AI&DS), Department of Computer Science and Engineering, Graphic Era (Deemed to be University), Dehradun, shall be carried out by the undersigned under the supervision of **Mr. Kuldeep Nautiyal**, Assistant Professor.

- Ayush Raturi - 2021672 - Signature: __________
- Aman Bhatt - 2021646 - Signature: __________

Supervisor Signature: __________  
Head of Department Signature: __________

---

## Table of Contents

1. Introduction and Problem Statement  
2. Objectives  
3. Project Work Carried Out  
4. Future Work Plan  
5. Weekly Task Progress  
6. References

---

## Chapter 1: Introduction and Problem Statement

### 1.1 Introduction
CSE LifeOS is an AI-powered, full-stack academic operating platform developed for B.Tech CSE students. The platform combines study planning, task and habit management, AI guidance, behavior analytics, curated learning resources, and workflow orchestration into one unified web application.

Unlike generic productivity tools, CSE LifeOS is designed for engineering use-cases such as syllabus-based planning, coding preparation, interview readiness, and context-aware learning guidance.

### 1.2 Problem Statement
Students face fragmented workflows across multiple apps and often lack:

- structured planning,
- contextual learning resources,
- execution tracking,
- intelligent recommendation support,
- and unified analytics.

**Problem Statement:**  
To design and develop an AI-powered centralized productivity and learning system that supports B.Tech CSE students in academics, coding practice, projects, habits, and placement preparation through automated planning, contextual recommendations, behavior tracking, and event-driven orchestration.

---

## Chapter 2: Objectives

1. Build a centralized web platform for tasks, habits, courses, planning, and analytics.
2. Implement adaptive daily/weekly planning based on user context and priorities.
3. Provide an AI assistant for planning and guidance using user activity context.
4. Build a Journey Road dashboard to show current stage and next actions.
5. Provide curated "what to study today" resources with completion tracking.
6. Integrate coding activity modules (GitHub/LeetCode sync).
7. Add workflow automation using n8n webhooks and scheduled workflows.
8. Use MongoDB as the unified persistent data store.

---

## Chapter 3: Project Work Carried Out

### 3.1 Current Tech Stack (Implemented)

- Frontend: React + Vite
- Backend: FastAPI (modular route architecture)
- Database: MongoDB
- Automation: n8n workflows (webhook + cron-driven)
- AI: OpenAI API-backed modules with fallback behavior
- ML: Burnout predictor model (RandomForest trained on synthetic dataset)

### 3.2 Implemented Backend Modules

- Auth & User Preferences Module
- Task Management Module
- Habit Management Module
- Activity Logger Module
- Course & Syllabus Parsing Module
- Planner Module
- Journey Module (milestone road)
- Resource Module (topic-based curated learning links + mark done)
- Analytics Module
- Burnout Prediction Module
- Integration Module (GitHub/LeetCode sync)
- Notification Module
- Admin Snapshot Module
- Orchestration Module (n8n provider flow)

### 3.3 Implemented Frontend Modules

- Login / Register
- Dashboard (Journey Road, plan blocks, ProgressPipe, resource cards)
- Tasks
- Habits
- Courses / Syllabus
- Planner
- Activity Logger
- AI Chat
- Analytics
- News Feed
- Integrations
- Settings

### 3.4 Key Implemented Features

- JWT-based auth flow
- CRUD for tasks/habits/courses
- Syllabus text parser to topic list + difficulty labels
- Daily adaptive plan generation
- AI-personalized study/resource suggestions
- Resource completion tracking
- Context-aware AI chat history
- Burnout risk prediction endpoint
- Analytics: trend, consistency, progress-pipe, coding heatmap summary
- n8n webhook orchestration endpoints

### 3.5 UML / Architecture Diagram Code

> Paste generated diagram image in report where needed, or render the following Mermaid directly.

```mermaid
flowchart LR
  A[React Frontend] --> B[FastAPI Backend]
  B --> C[(MongoDB)]
  B --> D[n8n Orchestrator]
  D --> B
  B --> E[OpenAI API]
  B --> F[Burnout ML Service]
  B --> G[GitHub/LeetCode Sync]
```

### 3.6 Module Interaction Diagram Code

```mermaid
classDiagram
  class User
  class Tasks
  class Habits
  class ActivityLogs
  class Courses
  class SyllabusTopics
  class Plans
  class ResourceLogs
  class AIChats
  class BurnoutScores

  User "1" --> "*" Tasks
  User "1" --> "*" Habits
  User "1" --> "*" ActivityLogs
  User "1" --> "*" Courses
  Courses "1" --> "*" SyllabusTopics
  User "1" --> "*" Plans
  User "1" --> "*" ResourceLogs
  User "1" --> "*" AIChats
  User "1" --> "*" BurnoutScores
```

### 3.7 n8n Workflow Diagram Code

```mermaid
flowchart TD
  W1[Webhook user-created] --> N1[Acknowledge / onboarding flow]
  W2[Webhook task-completed] --> N2[Productivity event]
  W3[Webhook ai-chat] --> N3[AI assist workflow]
  C1[Cron daily planner] --> N4[Generate plans]
  C2[Cron habit reminder] --> N5[Create notifications]
  C3[Cron integration sync] --> N6[Sync coding activity]
```

### 3.8 Suggested Screenshot Placeholders

- Figure 1: Dashboard with Journey Road
- Figure 2: Today Study Resources with embedded playlist card
- Figure 3: Planner page and generated plan blocks
- Figure 4: Analytics page (trend + burnout)
- Figure 5: n8n execution log screen

---

## Chapter 4: Future Work Plan

| S. No. | Work Description | Duration |
|---|---|---|
| 1 | Integrate full PDF OCR pipeline for scanned syllabus docs | 12 days |
| 2 | Production-grade recommendation ranking model | 15 days |
| 3 | Real OAuth-based GitHub + LeetCode official integration flow | 14 days |
| 4 | Add drag-drop planner with auto-rescheduling | 10 days |
| 5 | Add cohort analytics + controlled A/B experimentation module | 14 days |
| 6 | Add deployment pipeline and monitoring stack | 12 days |

---

## Chapter 5: Weekly Task Progress

| Week | Work Allocated | Completed | Remarks |
|---|---|---|---|
| 1 | Problem analysis + requirements | Yes | Domain-specific CSE workflow finalized |
| 2 | Architecture + module boundaries | Yes | Backend/Frontend/AI modular breakdown done |
| 3 | Auth + user profile + task/habit modules | Yes | Core productivity modules operational |
| 4 | Course + syllabus + planner implementation | Yes | Endpoints and UI integrated |
| 5 | AI chat + analytics + burnout model | Yes | Context chat and predictor active |
| 6 | Journey Road + resource recommendation system | Yes | Dashboard upgraded significantly |
| 7 | n8n workflow integration and testing | Partial | ai-chat stable, others refined and reimported |
| 8 | UI polish + end-to-end verification | Yes | Rich UI and smoke-tested flows |

---

## Conclusion

At this stage, CSE LifeOS has evolved into a functional and modular academic operating platform. The implemented system demonstrates practical value through intelligent planning, guided resource discovery, workflow automation, and measurable progress visibility. The current prototype is suitable for academic evaluation and further extension into a production-ready student intelligence platform.

---

## References

1. GitHub REST API Docs: https://docs.github.com/en/rest  
2. LeetCode GraphQL Endpoint: https://leetcode.com/graphql  
3. OpenAI API Docs: https://platform.openai.com/docs/api-reference  
4. FastAPI Documentation: https://fastapi.tiangolo.com/  
5. MongoDB Documentation: https://www.mongodb.com/docs/  
6. n8n Documentation: https://docs.n8n.io/

---

## Appendix A: Detailed Working of Each Module (Trigger -> Processing -> Output)

### A.1 Auth & User Module
- Trigger:
  - User clicks `Register` or `Login` on frontend.
- Processing:
  - Frontend calls `/api/auth/register` or `/api/auth/login`.
  - Backend validates payload using Pydantic schemas.
  - Password is hashed using `pbkdf2_sha256`.
  - On success, JWT token is generated and returned.
- Output:
  - `access_token` + user profile object.

### A.2 User Preferences Module
- Trigger:
  - User updates settings from `Settings` page.
- Processing:
  - Frontend calls `/api/users/me/preferences`.
  - Backend updates user document fields (`preferred_topics`, `daily_study_hours`, `timezone`, integrations usernames).
- Output:
  - Updated user profile returned and used by planning/news/resource recommendation modules.

### A.3 Task Management Module
- Trigger:
  - User creates/updates/completes/deletes task from `Tasks` page.
- Processing:
  - CRUD endpoints in `/api/tasks`.
  - On task completion, backend logs activity and emits orchestration event (`task_completed`) to n8n.
- Output:
  - Updated task list and activity records for analytics/planner.

### A.4 Habit Management Module
- Trigger:
  - User adds habit and clicks `Mark Done`.
- Processing:
  - `/api/habits` stores habit definition.
  - `/api/habits/{id}/mark` updates streak and stores a habit log entry.
- Output:
  - Updated streak and consistency logs used in analytics.

### A.5 Activity Logger Module
- Trigger:
  - User clicks `Start` / `Stop` in Activity Logger.
- Processing:
  - `/api/activity/start` creates a session with start time.
  - `/api/activity/stop` computes duration and focus score using interruptions + session length.
- Output:
  - Session record with `duration_minutes`, `focus_score`, and derived fields for trend charts.

### A.6 Course & Syllabus Module
- Trigger:
  - User creates course and submits syllabus text.
- Processing:
  - `/api/courses` creates course.
  - `/api/courses/syllabus/parse` splits text into topics and assigns rule-based difficulty (`easy/medium/hard`) + estimated hours.
  - Topics are stored in `syllabus_topics`.
- Output:
  - Structured topic list used by planner and resource recommender.

### A.7 Planner Module (Adaptive Daily Plan)
- Trigger:
  - User clicks `Generate Plan` OR scheduled n8n flow triggers internal planner endpoint.
- Processing:
  - Backend reads pending tasks + active habits + syllabus topics.
  - Prioritizes and creates plan blocks (`slot`, `title`, `type`, `priority`).
  - Stores generated plan in MongoDB `plans`.
- Output:
  - Daily/weekly plan shown on Dashboard and Planner page.

### A.8 Journey Road Module
- Trigger:
  - Dashboard load.
- Processing:
  - `/api/journey/road` computes milestone states from current user data:
    - profile, syllabus, planner, execution, habits, readiness.
  - Calculates journey progress percentage.
- Output:
  - Road nodes (`done/in_progress/locked`) + next action recommendation.

### A.9 Study Resources Module (Curated Learning Inside Platform)
- Trigger:
  - Dashboard load (`What To Study Today`) and user clicks `Mark Done`.
- Processing:
  - `/api/resources/today` reads current plan + user preferred topics.
  - Topic inference maps plan items to curated resource bank (playlist/video/notes links).
  - `/api/resources/mark-done` records completion in `study_resource_logs`.
- Output:
  - Curated cards with links/embeds + completion status.

### A.10 AI Chatbot Module
- Trigger:
  - User sends message in `AI Assistant`.
- Processing:
  - `/api/ai/chat` fetches recent tasks, activity, burnout context.
  - Sends context + user query to OpenAI Chat Completions API.
  - Stores response in `ai_chats`.
  - Emits `ai_chat` event to n8n webhook.
- Output:
  - Context-aware recommendation response + persistent chat history.

### A.11 News Recommendation Module (Preference-Aware)
- Trigger:
  - User opens News page.
- Processing:
  - Backend builds personalized query from goal + preferred topics.
  - If OpenAI key exists, it refines query phrase.
  - Uses News API to fetch latest relevant articles.
- Output:
  - News cards + `query_used` for transparency.

### A.12 Burnout Prediction Module (Detailed Flow)
- Trigger:
  - User clicks burnout predict button in Analytics OR n8n workflow sends prediction request.
- Processing:
  - Endpoint `/api/burnout/predict` receives features:
    - `time_spent`, `tasks_completed`, `tasks_skipped`, `inactive_days`, `stress_level`.
  - Loads trained model (`burnout_model.pkl`) generated by `train_burnout_model.py`.
  - Model used: **RandomForestClassifier** (trained on synthetic dataset).
  - Performs inference and probability estimation.
  - Stores prediction in `burnout_scores`.
- Output:
  - JSON response: `{ burnout: LOW/HIGH, confidence: <value> }`.

### A.13 Analytics & Reporting Module
- Trigger:
  - Dashboard/Analytics page load.
- Processing:
  - Aggregates from tasks, activity logs, habits, coding activity, burnout scores.
  - Endpoints:
    - `/api/analytics/summary`
    - `/api/analytics/activity-trend`
    - `/api/analytics/progress-pipe`
    - `/api/analytics/habit-consistency`
    - `/api/analytics/coding-heatmap`
- Output:
  - Completion %, trend series, consistency score, coding stats.

### A.14 Integration Module (GitHub/LeetCode)
- Trigger:
  - User clicks sync buttons OR n8n nightly sync workflow.
- Processing:
  - GitHub sync tries public events API for configured username.
  - LeetCode sync stores structured daily activity sample (prototype-safe flow).
  - Data stored in `github_activity` and `leetcode_activity`.
- Output:
  - Heatmap-ready activity data for analytics/dashboard.

### A.15 Notification Module
- Trigger:
  - User creates manual notification OR n8n scheduled workflows create reminders.
- Processing:
  - `/api/notifications` stores title/message/channel/schedule in MongoDB.
- Output:
  - Notification list for in-app delivery logic.

### A.16 Orchestration Module (n8n-driven)
- Trigger:
  - Backend emits events (`user_created`, `task_completed`, `ai_chat`) on key actions.
  - n8n cron and webhook workflows trigger automation.
- Processing:
  - Provider routing through `ORCHESTRATION_PROVIDER`.
  - Internal endpoints guarded by `x-event-token` for automation actions.
- Output:
  - Automated flow execution (planner generation, reminders, integration sync, etc.).

### A.17 Admin/Research Module
- Trigger:
  - Admin endpoints called for monitoring/export.
- Processing:
  - Aggregates system-level counts and module snapshots.
- Output:
  - Operational health snapshots for review and experimentation baselines.

---

## Appendix B: Updated Methodology (Code-Aligned for Research Paper)

### 3.1 System Architecture Overview
The implemented CSE LifeOS framework follows a modular full-stack architecture:

1. User, Auth, and Preference Module  
2. Course and Syllabus Topic Structuring Module  
3. Rule-Based Planning and Scheduling Module  
4. AI Assistant and Roadmap Generation Module  
5. Analytics, Burnout Prediction, and Automation Module  

The frontend is built with **React (Vite)** and communicates with a **FastAPI** backend through REST APIs. Core academic and behavioral data is stored in **MongoDB**. Event-driven and scheduled automation is handled through **n8n workflows** integrated via webhooks and secured internal orchestration endpoints.

### 3.2 Data Collection and Integration
The system combines static profile information and dynamic usage telemetry.

Static data includes:
- User profile and goal metadata
- Course records and syllabus text inputs
- User preferences such as timezone, daily study hours, and preferred topics

Dynamic data includes:
- Task lifecycle events (pending/completed status)
- Habit completion logs and streaks
- Activity sessions (start/stop, interruptions, duration)
- Burnout prediction records (score, confidence, input features)
- AI chat interactions and context snapshots
- GitHub and LeetCode integration activity records

GitHub integration currently uses public events API ingestion, while LeetCode sync is implemented as a safe structured prototype entry generator. This keeps the analytics pipeline functional without relying on unstable unofficial endpoints.

### 3.3 Syllabus Structuring and Topic Extraction Method
In the current implementation, syllabus ingestion is **raw-text based** (not direct PDF parsing).

Input:
- `course_id`
- `raw_text` syllabus content submitted through `/api/courses/syllabus/parse`

Processing pipeline:
1. Text line segmentation by newline and whitespace normalization.
2. Rule-based topic extraction from non-empty lines.
3. Difficulty assignment using keyword heuristics:  
   - `hard`: terms such as *dp*, *graph*, *system design*, *compiler*, *advanced*  
   - `medium`: terms such as *tree*, *dbms*, *os*, *network*, *oop*  
   - fallback: `easy`
4. Estimated hours mapping based on assigned difficulty (2/4/6 hours).
5. Persistent storage in `syllabus_topics` collection.

Output:
- Ordered topic objects with `title`, `difficulty`, `estimated_hours`, and metadata fields.

### 3.4 Intelligent Planning and Recommendation Method
The deployed planner is a deterministic adaptive scheduler implemented at `/api/plans/generate`.

Inputs:
- Pending tasks sorted by priority and creation time
- Active habits
- Parsed syllabus topics (difficulty-prioritized)
- Optional date override

Generation logic:
1. Build a day key (requested date or current date).
2. Select top pending tasks, active habits, and difficult topics.
3. Allocate one-hour slots sequentially from 07:00 onward.
4. Create plan blocks with fields `{slot, title, type, priority}`.
5. Store generated plan document in MongoDB `plans`.

Current scheduler behavior intentionally uses transparent rules to support reproducibility and explainability. The architecture keeps upgrade space for future weighted or ML-based optimization models.

### 3.5 AI, Burnout Modeling, and Orchestration
**AI Assistant:**  
The AI chat module builds context from recent tasks, recent activity logs, and latest burnout score, then calls OpenAI Chat Completions. If API access is unavailable, a deterministic fallback response is generated to preserve system continuity.

**Burnout Model:**  
Burnout prediction uses a trained `RandomForestClassifier` on a synthetic feature dataset with five variables:
- `time_spent`
- `tasks_completed`
- `tasks_skipped`
- `inactive_days`
- `stress_level`

Predictions are stored in `burnout_scores` with confidence values for downstream analytics and adaptive interventions.

**Orchestration Layer:**  
The backend emits event payloads and routes them by provider (`n8n` by default, optional Make.com). Internal automation endpoints are guarded using `x-event-token` verification for secure machine-to-machine calls.

### 3.6 n8n Workflow Methodology and Figure Insertion
The project includes 8 workflow definitions covering webhook-triggered and scheduled automation:

1. New User Onboarding (`workflow_1_new_user_onboarding.json`)
2. Task Completion Event (`workflow_2_task_completion.json`)
3. Daily Planner Pipeline (`workflow_3_daily_planner.json`)
4. Burnout Monitoring Pipeline (`workflow_4_burnout_monitoring.json`)
5. AI Assistant Webhook (`workflow_5_ai_assistant.json`)
6. Habit Reminder Daily (`workflow_6_habit_reminder_daily.json`)
7. Daily Plan Autogeneration (`workflow_7_daily_plan_autogen.json`)
8. Nightly Integration Sync (`workflow_8_integration_sync_nightly.json`)

Suggested workflow figure block for the paper (replace image paths after exporting screenshots from n8n canvas):

```md
![Figure 3.2: n8n Workflow 1 - New User Onboarding](n8n/images/workflow_1_new_user_onboarding.png)
![Figure 3.3: n8n Workflow 2 - Task Completion](n8n/images/workflow_2_task_completion.png)
![Figure 3.4: n8n Workflow 3 - Daily Planner](n8n/images/workflow_3_daily_planner.png)
![Figure 3.5: n8n Workflow 4 - Burnout Monitoring](n8n/images/workflow_4_burnout_monitoring.png)
![Figure 3.6: n8n Workflow 5 - AI Assistant](n8n/images/workflow_5_ai_assistant.png)
![Figure 3.7: n8n Workflow 6 - Habit Reminder Daily](n8n/images/workflow_6_habit_reminder_daily.png)
![Figure 3.8: n8n Workflow 7 - Daily Plan Autogen](n8n/images/workflow_7_daily_plan_autogen.png)
![Figure 3.9: n8n Workflow 8 - Integration Sync Nightly](n8n/images/workflow_8_integration_sync_nightly.png)
```

If your report template supports subfigures, pair related workflows as:
- Event-driven: Workflows 1, 2, 5
- Scheduler/automation: Workflows 3, 6, 7, 8
- Intervention loop: Workflow 4
