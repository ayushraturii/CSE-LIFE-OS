# API examples

## Register
POST /api/auth/register
{
  "name": "Alice",
  "email": "alice@example.com",
  "password": "password123",
  "goal": "Placement at Amazon"
}

## Complete task
PATCH /api/tasks/{task_id}
{
  "status": "completed"
}

## AI chat
POST /api/ai/chat
{
  "message": "What should I focus on this week?"
}

## Habit create
POST /api/habits
{
  "title": "2 LeetCode daily",
  "frequency": "daily",
  "target_count": 1
}

## Activity start/stop
POST /api/activity/start
{
  "topic": "Dynamic Programming",
  "pomodoro_minutes": 25
}

POST /api/activity/stop
{
  "session_id": "SESSION_ID",
  "interruptions": 1,
  "notes": "Good focus"
}

## Planner generate
POST /api/plans/generate
{}

## Journey road (dashboard milestone path)
GET /api/journey/road

## Today resources (playlist/video/notes)
GET /api/resources/today

## Mark resource done
POST /api/resources/mark-done
{
  "link": "https://takeuforward.org/...",
  "title": "Striver A2Z DSA Sheet",
  "source": "Striver"
}

## Syllabus parse
POST /api/courses/syllabus/parse
{
  "course_id": "COURSE_ID",
  "raw_text": "Greedy\nDP\nGraphs\nBacktracking"
}
