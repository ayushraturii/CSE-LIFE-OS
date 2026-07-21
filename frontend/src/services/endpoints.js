import { api } from "./api";

export const authService = {
  register: (body) => api("/api/auth/register", { method: "POST", body }),
  login: (body) => api("/api/auth/login", { method: "POST", body }),
};

export const userService = {
  me: (token) => api("/api/users/me", { token }),
  updatePreferences: (token, body) => api("/api/users/me/preferences", { method: "PATCH", token, body }),
};

export const taskService = {
  list: (token) => api("/api/tasks", { token }),
  create: (token, body) => api("/api/tasks", { method: "POST", token, body }),
  update: (token, taskId, body) => api(`/api/tasks/${taskId}`, { method: "PATCH", token, body }),
  remove: (token, taskId) => api(`/api/tasks/${taskId}`, { method: "DELETE", token }),
};

export const roadmapService = {
  get: (token) => api("/api/roadmap", { token }),
  generate: (token, body) => api("/api/roadmap/generate", { method: "POST", token, body }),
};

export const chatService = {
  ask: (token, message) => api("/api/ai/chat", { method: "POST", token, body: { message } }),
  history: (token, limit = 20) => api(`/api/ai/history?limit=${limit}`, { token }),
};

export const analyticsService = {
  summary: (token) => api("/api/analytics/summary", { token }),
  trend: (token) => api("/api/analytics/activity-trend", { token }),
  progressPipe: (token) => api("/api/analytics/progress-pipe", { token }),
  habitConsistency: (token) => api("/api/analytics/habit-consistency", { token }),
  codingHeatmap: (token) => api("/api/analytics/coding-heatmap", { token }),
};

export const newsService = {
  list: (token) => api("/api/news", { token }),
};

export const burnoutService = {
  predict: (token, body) => api("/api/burnout/predict", { method: "POST", token, body }),
};

export const habitService = {
  list: (token) => api("/api/habits", { token }),
  create: (token, body) => api("/api/habits", { method: "POST", token, body }),
  update: (token, habitId, body) => api(`/api/habits/${habitId}`, { method: "PATCH", token, body }),
  mark: (token, habitId) => api(`/api/habits/${habitId}/mark`, { method: "POST", token }),
  remove: (token, habitId) => api(`/api/habits/${habitId}`, { method: "DELETE", token }),
};

export const activityService = {
  list: (token) => api("/api/activity", { token }),
  start: (token, body) => api("/api/activity/start", { method: "POST", token, body }),
  stop: (token, body) => api("/api/activity/stop", { method: "POST", token, body }),
};

export const courseService = {
  list: (token) => api("/api/courses", { token }),
  create: (token, body) => api("/api/courses", { method: "POST", token, body }),
  parseSyllabus: (token, body) => api("/api/courses/syllabus/parse", { method: "POST", token, body }),
  topics: (token, courseId) => api(`/api/courses/syllabus/${courseId}`, { token }),
};

export const plannerService = {
  generate: (token, body = {}) => api("/api/plans/generate", { method: "POST", token, body }),
  today: (token) => api("/api/plans/today", { token }),
  weekly: (token) => api("/api/plans/weekly", { token }),
};

export const journeyService = {
  road: (token) => api("/api/journey/road", { token }),
};

export const resourceService = {
  today: (token) => api("/api/resources/today", { token }),
  history: (token) => api("/api/resources/history", { token }),
  markDone: (token, body) => api("/api/resources/mark-done", { method: "POST", token, body }),
};

export const integrationService = {
  syncGithub: (token) => api("/api/integrations/github/sync", { method: "POST", token }),
  syncLeetcode: (token) => api("/api/integrations/leetcode/sync", { method: "POST", token }),
  overview: (token) => api("/api/integrations/overview", { token }),
  heatmap: (token) => api("/api/integrations/coding-heatmap", { token }),
};

export const notificationService = {
  list: (token) => api("/api/notifications", { token }),
  create: (token, body) => api("/api/notifications", { method: "POST", token, body }),
};
