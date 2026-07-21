import { useEffect, useState } from "react";
import Card from "../../components/Card";
import { useAuth } from "../../context/AuthContext";
import { activityService } from "../../services/endpoints";

export default function Activity() {
  const { token } = useAuth();
  const [sessions, setSessions] = useState([]);
  const [topic, setTopic] = useState("DSA");
  const [pomodoroMinutes, setPomodoroMinutes] = useState(25);
  const [activeSessionId, setActiveSessionId] = useState("");
  const [interruptions, setInterruptions] = useState(0);
  const [notes, setNotes] = useState("");
  const [loading, setLoading] = useState(false);

  async function load() {
    const data = await activityService.list(token);
    setSessions(data.sessions || []);
  }

  useEffect(() => { load(); }, []);

  async function startSession() {
    setLoading(true);
    const res = await activityService.start(token, { topic, pomodoro_minutes: Number(pomodoroMinutes || 25) });
    setActiveSessionId(res.session_id);
    await load();
    setLoading(false);
  }

  async function stopSession() {
    if (!activeSessionId) return;
    setLoading(true);
    await activityService.stop(token, { session_id: activeSessionId, interruptions, notes });
    setActiveSessionId("");
    setInterruptions(0);
    setNotes("");
    await load();
    setLoading(false);
  }

  const completedSessions = sessions.filter((s) => s.ended_at).length;
  const totalMinutes = sessions.reduce((acc, s) => acc + (s.duration_minutes || 0), 0);
  const avgFocus = sessions.length
    ? Math.round(sessions.reduce((acc, s) => acc + (s.focus_score || 0), 0) / sessions.length)
    : 0;

  return (
    <div className="page">
      <h1>Activity Logger</h1>
      <div className="grid-3">
        <Card title="Completed Sessions">{completedSessions}</Card>
        <Card title="Total Focus Minutes">{totalMinutes}</Card>
        <Card title="Average Focus Score">{avgFocus}</Card>
      </div>
      <Card title="Study Session Logger">
        <div className="stack">
          <div className="row">
            <input value={topic} onChange={(e) => setTopic(e.target.value)} placeholder="Topic (e.g., Graphs, DP, System Design)" />
            <input
              type="number"
              min="10"
              max="180"
              value={pomodoroMinutes}
              onChange={(e) => setPomodoroMinutes(Number(e.target.value || 25))}
              placeholder="Pomodoro minutes"
            />
          </div>
          <div className="row">
            <input
              type="number"
              min="0"
              value={interruptions}
              onChange={(e) => setInterruptions(Number(e.target.value || 0))}
              placeholder="Interruptions"
            />
            <input value={notes} onChange={(e) => setNotes(e.target.value)} placeholder="Quick notes..." />
          </div>
          <div className="row">
            <button className="btn" onClick={startSession} disabled={loading || !!activeSessionId}>
              {loading ? "Working..." : "Start Session"}
            </button>
            <button className="btn ghost" onClick={stopSession} disabled={loading || !activeSessionId}>
              {loading ? "Working..." : "Stop Session"}
            </button>
            {activeSessionId ? <span className="muted">Active session running</span> : <span className="muted">No active session</span>}
          </div>
        </div>
      </Card>
      <Card title="Recent Sessions">
        <ul className="list">
          {sessions.slice(0, 20).map((s) => (
            <li key={s.id || s._id}>
              <strong>{s.topic || "General"}</strong> - {s.duration_minutes || 0} min - focus: {s.focus_score || 0}
              {s.interruptions !== undefined ? ` - interruptions: ${s.interruptions}` : ""}
              {s.notes ? ` - notes: ${s.notes}` : ""}
            </li>
          ))}
        </ul>
      </Card>
    </div>
  );
}
