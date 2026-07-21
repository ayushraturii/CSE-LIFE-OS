# Architecture Notes

Event flow:
React -> Backend API -> n8n-first orchestration -> AI/ML services -> MongoDB.

Provider selection:
- `ORCHESTRATION_PROVIDER=n8n` uses event-specific n8n webhooks.
- `ORCHESTRATION_PROVIDER=make` sends event payload to one Make.com webhook.

Collections:
- users
- tasks
- habits
- habit_logs
- courses
- syllabus_topics
- plans
- notifications
- study_resource_logs
- roadmaps
- activity_logs
- burnout_scores
- ai_chats
- github_activity
- leetcode_activity

New intelligent dashboard pipeline:
- Planner generates today's items.
- Journey module computes milestone road (done/in-progress/locked).
- Resources module maps plan topics to curated teacher playlists/videos/notes.
- User marks learning resources done; progress is persisted for feedback loops.
