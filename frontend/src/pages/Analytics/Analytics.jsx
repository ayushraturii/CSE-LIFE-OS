import { useEffect, useState } from "react";
import Card from "../../components/Card";
import { useAuth } from "../../context/AuthContext";
import { analyticsService, burnoutService } from "../../services/endpoints";

export default function Analytics() {
  const { token } = useAuth();
  const [trend, setTrend] = useState([]);
  const [prediction, setPrediction] = useState(null);
  const [habitStats, setHabitStats] = useState(null);
  const [codingStats, setCodingStats] = useState(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    setLoading(true);
    Promise.all([
      analyticsService.trend(token),
      analyticsService.habitConsistency(token),
      analyticsService.codingHeatmap(token),
    ]).then(([t, h, c]) => {
      setTrend(t.trend || []);
      setHabitStats(h);
      setCodingStats(c);
      setLoading(false);
    });
  }, [token]);

  const runBurnoutPrediction = async () => {
    const res = await burnoutService.predict(token, {
      time_spent: 7,
      tasks_completed: 2,
      tasks_skipped: 3,
      inactive_days: 1,
      stress_level: 4,
    });
    setPrediction(res);
  };

  return (
    <div className="page">
      <h1>Analytics</h1>
      {loading ? <p className="muted">Loading analytics...</p> : null}
      <div className="grid-2">
        <Card title="Recent Activity Trend">
          <ul className="list">
            {trend.slice(-10).map((t, i) => <li key={i}>{t.date}: {t.tasks_completed} done, {t.tasks_skipped} skipped, {t.time_spent}h</li>)}
          </ul>
        </Card>
        <Card title="Burnout Predictor">
          <button className="btn" onClick={runBurnoutPrediction}>Run Prediction</button>
          {prediction && <p>{prediction.burnout} ({prediction.confidence})</p>}
        </Card>
      </div>
      <div className="grid-2">
        <Card title="Habit Consistency">
          <p>Active Habits: {habitStats?.active_habits ?? "..."}</p>
          <p>Marks (14d): {habitStats?.marks_last_14_days ?? "..."}</p>
          <p>Total Streak: {habitStats?.streak_total ?? "..."}</p>
        </Card>
        <Card title="Coding Heatmap Summary">
          <p>GitHub events: {codingStats?.github_activity_count ?? "..."}</p>
          <p>LeetCode entries: {codingStats?.leetcode_activity_count ?? "..."}</p>
          <p>GitHub Profile: {codingStats?.github_profile?.name || codingStats?.github_profile?.username || "Not synced"}</p>
          <p>LeetCode Profile: {codingStats?.leetcode_profile?.name || codingStats?.leetcode_profile?.username || "Not synced"}</p>
          {codingStats?.leetcode_profile?.difficulty_breakdown ? (
            <p>
              LC Solved: {codingStats?.leetcode_profile?.problems_solved ?? 0} | E:
              {codingStats?.leetcode_profile?.difficulty_breakdown?.easy ?? 0} M:
              {codingStats?.leetcode_profile?.difficulty_breakdown?.medium ?? 0} H:
              {codingStats?.leetcode_profile?.difficulty_breakdown?.hard ?? 0}
            </p>
          ) : null}
          <p>Top GitHub Repos: {(codingStats?.github_top_repositories || []).length}</p>
          <ul className="list">
            {(codingStats?.github_top_repositories || []).slice(0, 5).map((repo, idx) => (
              <li key={repo.full_name || `${repo.name}-${idx}`}>
                <a href={repo.url} target="_blank" rel="noreferrer">{repo.full_name || repo.name}</a> - ⭐ {repo.stars ?? 0}
              </li>
            ))}
          </ul>
        </Card>
      </div>
    </div>
  );
}
