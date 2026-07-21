## 3. Methodology

### 3.1 System Architecture Overview
The proposed CSE LifeOS platform is implemented as a modular, full-stack academic assistance system designed for personalized planning, execution tracking, and adaptive support for computer science learners. The architecture is composed of five functional layers: (i) user authentication and preference management, (ii) course and syllabus topic structuring, (iii) rule-based study planning, (iv) AI-assisted guidance and roadmap generation, and (v) analytics, burnout prediction, and workflow automation.

The client interface is implemented using React with Vite, while backend services are exposed through FastAPI-based REST endpoints. Persistent storage is provided by MongoDB for user, planning, analytics, and integration records. Event-driven and scheduled automation is operationalized through n8n workflows connected to backend webhooks and internal secured orchestration endpoints.

### 3.2 Data Collection and Integration Strategy
The methodology integrates both static and dynamic learner data to generate actionable study intelligence.

Static data includes profile-level and planning context fields such as user goal statements, course records, syllabus text inputs, timezone preferences, daily study-hour preferences, and selected topic interests.

Dynamic data includes continuously updated behavioral and performance indicators, including task state transitions, habit logs and streak continuity, activity session records (with interruption metadata), burnout prediction outputs, AI chat interaction history, and coding-platform activity traces.

For coding analytics, GitHub activity is ingested through public event feeds associated with configured usernames. LeetCode integration is currently implemented as a structured prototype-safe ingestion path to maintain pipeline stability under non-standardized public interfaces. This design enables end-to-end analytics continuity while preserving extensibility for future production-grade connectors.

### 3.3 Syllabus Structuring and Topic Extraction
The current syllabus processing approach is text-driven and heuristic, aligned with the implemented backend route `/api/courses/syllabus/parse`.

Given a course identifier and raw syllabus text, the parser performs line-level segmentation and normalization, extracts non-empty topical units, and assigns difficulty labels using deterministic keyword heuristics. Topics containing higher-complexity terms (e.g., dynamic programming, graph-based design, compiler, advanced system topics) are labeled as hard, while intermediate systems and core CS markers (e.g., DBMS, OS, networks, OOP, tree structures) are labeled as medium; remaining entries are labeled as easy.

Each topic is additionally mapped to an estimated effort band (2, 4, or 6 hours for easy, medium, and hard categories, respectively). The resulting ordered topic records are stored in the `syllabus_topics` collection and reused by downstream planning and recommendation modules.

### 3.4 Study Planning and Scheduling Method
Daily plan generation is implemented as a deterministic adaptive scheduler at `/api/plans/generate`. The planner operates on pending task queues, active habits, and parsed syllabus topics, with optional date overrides.

The algorithm first constructs a day key and retrieves prioritized pending tasks, then appends selected high-priority topical drill items and habit blocks. Time slots are allocated in one-hour increments beginning at 07:00. Each generated plan entry is represented as a structured block containing slot, title, item type, and priority metadata. The finalized plan is persisted in MongoDB (`plans`) for dashboard rendering and historical review.

This rule-based method was intentionally adopted for transparency, reproducibility, and interpretability in the prototype phase. The module boundary is maintained to support future substitution with weighted optimization or learning-based scheduling models.

### 3.5 AI Assistance, Burnout Modeling, and Secure Orchestration
The AI assistant module constructs a contextual prompt from recent tasks, activity logs, and latest burnout state, and then queries the OpenAI Chat Completions API for actionable guidance. To ensure graceful degradation, a deterministic fallback response path is executed when external API calls are unavailable.

Burnout assessment is implemented using a RandomForestClassifier trained on a synthetic feature matrix comprising `time_spent`, `tasks_completed`, `tasks_skipped`, `inactive_days`, and `stress_level`. Inference outputs include categorical burnout class and confidence score, which are persisted in the `burnout_scores` collection for analytics and adaptive intervention logic.

Automation interoperability is managed by a provider-routed orchestration service (default: n8n; optional: Make.com). Internal machine-triggered endpoints are protected through token-based header validation (`x-event-token`) to enforce secure event execution across autonomous workflows.

### 3.6 n8n Workflow Methodology and Visual Documentation
To operationalize event handling and scheduled interventions, eight n8n workflows are integrated into the methodology pipeline:

1. Workflow 1: New User Onboarding (`workflow_1_new_user_onboarding.json`)
2. Workflow 2: Task Completion Event (`workflow_2_task_completion.json`)
3. Workflow 3: Daily Planner Pipeline (`workflow_3_daily_planner.json`)
4. Workflow 4: Burnout Monitoring Pipeline (`workflow_4_burnout_monitoring.json`)
5. Workflow 5: AI Assistant Webhook (`workflow_5_ai_assistant.json`)
6. Workflow 6: Daily Habit Reminder (`workflow_6_habit_reminder_daily.json`)
7. Workflow 7: Daily Plan Autogeneration (`workflow_7_daily_plan_autogen.json`)
8. Workflow 8: Nightly Integration Sync (`workflow_8_integration_sync_nightly.json`)

For manuscript integration, workflow canvas exports may be inserted as Fig. 3.2 to Fig. 3.9 using the corresponding image filenames in `n8n/images/`. A grouped presentation strategy is recommended: event-driven workflows (1, 2, 5), scheduled planning and reminders (3, 6, 7, 8), and burnout intervention loop (4).
