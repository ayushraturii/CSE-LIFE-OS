# n8n Workflows

Use this folder only when:
- `ORCHESTRATION_PROVIDER=n8n`

Import in order:
1. workflow_1_new_user_onboarding.json
2. workflow_2_task_completion.json
3. workflow_3_daily_planner.json
4. workflow_4_burnout_monitoring.json
5. workflow_5_ai_assistant.json
6. workflow_6_habit_reminder_daily.json
7. workflow_7_daily_plan_autogen.json
8. workflow_8_integration_sync_nightly.json

Required credentials:
- MongoDB
- SMTP/Email
- OpenAI
- Gemini API key (as n8n env var `GEMINI_API_KEY`) for fallback

Workflow 5 (AI Assistant) request body expected from backend:
- `user_id` (string)
- `user_name` (string)
- `goal` (string)
- `message` (string)
- `context` (object: `recent_tasks`, `recent_activity`, `burnout`)

Workflow 5 response body:
- `{ "reply": "<assistant text>", "source": "openai|gemini", "model_used": "<model>" }`

n8n env var:
- BACKEND_BASE_URL=http://localhost:8000
- INTERNAL_EVENT_TOKEN=<same as backend INTERNAL_EVENT_TOKEN>
- GEMINI_API_KEY=<your_google_gemini_api_key>

Single-flow orchestration note:
- Backend emits events through one provider at runtime.
- To switch to Make.com, set `ORCHESTRATION_PROVIDER=make` and set `MAKE_WEBHOOK_URL`.

Quick verification (n8n mode):
1. Set backend `.env`: `ORCHESTRATION_PROVIDER=n8n` and `N8N_BASE_URL=http://localhost:5678/webhook`.
2. Import `workflow_5_ai_assistant.json` and click **Activate**.
3. Ensure OpenAI credential is connected in the `Send Prompt to LLM` node.
4. Set `GEMINI_API_KEY` in n8n environment to enable Gemini fallback branch.
5. Call backend `POST /api/ai/chat` from your app; backend will forward payload to n8n webhook `/webhook/ai-chat`.
6. If n8n is down/error, backend auto-falls back to local OpenAI chat logic.
7. After changing env vars, restart n8n; otherwise `{{$env.GEMINI_API_KEY}}` stays empty in running process.
