import { useEffect, useMemo, useState } from "react";
import Card from "../../components/Card";
import { useAuth } from "../../context/AuthContext";
import {
  analyticsService,
  chatService,
  journeyService,
  plannerService,
  resourceService,
  taskService,
} from "../../services/endpoints";

export default function Dashboard() {
  const { token, user } = useAuth();
  const [summary, setSummary] = useState(null);
  const [tasks, setTasks] = useState([]);
  const [latestTip, setLatestTip] = useState("No assistant tip yet.");
  const [progressPipe, setProgressPipe] = useState([]);
  const [todayPlan, setTodayPlan] = useState([]);
  const [journey, setJourney] = useState({ progress: 0, nodes: [], next_action: "" });
  const [resources, setResources] = useState([]);
  const [loading, setLoading] = useState(false);

  async function loadDashboard() {
    setLoading(true);
    const results = await Promise.allSettled([
        analyticsService.summary(token),
        taskService.list(token),
        chatService.history(token, 1),
        analyticsService.progressPipe(token),
        plannerService.today(token),
        journeyService.road(token),
        resourceService.today(token),
      ]);

    const [s, t, h, pp, p, j, r] = results.map((x) => (x.status === "fulfilled" ? x.value : null));

    if (s) setSummary(s);
    if (t) setTasks(t.tasks || []);
    if (pp) setProgressPipe(pp.days || []);
    if (p) setTodayPlan((p.plan || {}).items || []);
    if (j) setJourney(j || { progress: 0, nodes: [], next_action: "" });
    if (r) setResources(r.resources || []);
    if (h && (h.chats || []).length) setLatestTip(h.chats[0].response);
    setLoading(false);
  }

  useEffect(() => {
    loadDashboard();

    function onFocus() {
      loadDashboard();
    }

    window.addEventListener("focus", onFocus);
    return () => window.removeEventListener("focus", onFocus);
  }, [token]);

  const pendingHigh = useMemo(
    () => tasks.filter((t) => t.status === "pending" && t.priority === "high").length,
    [tasks]
  );

  async function markResourceDone(resource) {
    await resourceService.markDone(token, {
      link: resource.link,
      title: resource.title,
      source: resource.provider || "manual",
    });
    const refreshed = await resourceService.today(token);
    setResources(refreshed.resources || []);
  }

  return (
    <div className="page">
      <h1>Welcome, {user?.name}</h1>
      <div className="row" style={{ marginBottom: 12 }}>
        <button className="btn ghost" onClick={loadDashboard} disabled={loading}>
          {loading ? "Refreshing..." : "Refresh Dashboard"}
        </button>
      </div>
      <div className="grid-3">
        <Card title="Completion Rate">{`${summary?.completion_rate ?? 0}%`}</Card>
        <Card title="Burnout Level">{summary?.burnout?.score ?? "UNKNOWN"}</Card>
        <Card title="High Priority Pending">{pendingHigh}</Card>
      </div>

      <Card title={`Journey Road (${journey.progress || 0}%)`}>
        <div className="road-track">
          {(journey.nodes || []).map((node) => (
            <div key={node.id} className={`road-node ${node.status}`}>
              <div className="road-dot" />
              <div className="road-content">
                <strong>{node.title}</strong>
                <small className="muted">{node.hint}</small>
              </div>
            </div>
          ))}
        </div>
        <p className="muted">Next: {journey.next_action || "Keep momentum"}</p>
      </Card>

      <Card title="Today's Focus Items">
        <ul className="list">
          {(todayPlan || []).slice(0, 6).map((item, idx) => (
            <li key={idx}>{item.slot} - {item.title} ({item.type || "task"})</li>
          ))}
        </ul>
      </Card>
      <Card title="Latest AI Guidance">
        <p className="muted">{latestTip}</p>
      </Card>

      <Card title="What To Study Today (Curated Resources)">
        <div className="resource-grid">
          {resources.map((res) => (
            <div key={res.link} className={`resource-card ${res.done ? "done" : ""}`}>
              <div className="resource-head">
                <strong>{res.title}</strong>
                <span className="muted">{res.provider} · {res.topic}</span>
              </div>
              {res.embed && (
                <iframe
                  className="resource-embed"
                  src={res.embed}
                  title={res.title}
                  allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
                  referrerPolicy="strict-origin-when-cross-origin"
                />
              )}
              <div className="row">
                <a className="btn ghost" href={res.link} target="_blank" rel="noreferrer">Open Source</a>
                <button className="btn" disabled={res.done} onClick={() => markResourceDone(res)}>
                  {res.done ? "Completed" : "Mark Done"}
                </button>
              </div>
            </div>
          ))}
        </div>
      </Card>

      <div className="grid-2">
        <Card title="Today Plan Blocks">
          <ul className="list">
            {todayPlan.slice(0, 6).map((item, idx) => (
              <li key={idx}>{item.slot} - {item.title}</li>
            ))}
          </ul>
        </Card>
        <Card title="ProgressPipe (14 days)">
          <div className="pipe-row">
            {progressPipe.map((d) => (
              <span
                key={d.date}
                title={`${d.date} ${d.completion}%`}
                className="pipe-dot"
                style={{ opacity: Math.max(0.2, (d.completion || 0) / 100) }}
              />
            ))}
          </div>
        </Card>
      </div>
    </div>
  );
}
