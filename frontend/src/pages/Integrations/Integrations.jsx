import { useEffect, useMemo, useState } from "react";
import Card from "../../components/Card";
import { useAuth } from "../../context/AuthContext";
import { integrationService } from "../../services/endpoints";

export default function Integrations() {
  const { token } = useAuth();
  const [status, setStatus] = useState("");
  const [overview, setOverview] = useState({ github: { profile: null, top_repositories: [] }, leetcode: { profile: null } });
  const [loading, setLoading] = useState(false);

  async function loadOverview() {
    const data = await integrationService.overview(token);
    setOverview(data || { github: { profile: null, top_repositories: [] }, leetcode: { profile: null } });
  }

  useEffect(() => {
    loadOverview();
  }, [token]);

  async function syncGithub() {
    setLoading(true);
    const data = await integrationService.syncGithub(token);
    setStatus(data?.message || "GitHub sync completed.");
    await loadOverview();
    setLoading(false);
  }

  async function syncLeetcode() {
    setLoading(true);
    const data = await integrationService.syncLeetcode(token);
    setStatus(data?.message || "LeetCode sync completed.");
    await loadOverview();
    setLoading(false);
  }

  const lc = overview.leetcode?.profile;
  const gh = overview.github?.profile;
  const repos = overview.github?.top_repositories || [];

  const lcBreakdown = lc?.difficulty_breakdown || { easy: 0, medium: 0, hard: 0 };
  const lcTotal = lc?.problems_solved || (lcBreakdown.easy + lcBreakdown.medium + lcBreakdown.hard);
  const easyPct = lcTotal ? Math.round((lcBreakdown.easy / lcTotal) * 100) : 0;
  const mediumPct = lcTotal ? Math.round((lcBreakdown.medium / lcTotal) * 100) : 0;
  const hardPct = lcTotal ? Math.round((lcBreakdown.hard / lcTotal) * 100) : 0;

  const donutStyle = useMemo(() => {
    const easyDeg = (easyPct / 100) * 360;
    const mediumDeg = (mediumPct / 100) * 360;
    return {
      width: 170,
      height: 170,
      borderRadius: "50%",
      margin: "0 auto",
      background: `conic-gradient(#22c55e 0deg ${easyDeg}deg, #f59e0b ${easyDeg}deg ${easyDeg + mediumDeg}deg, #ef4444 ${easyDeg + mediumDeg}deg 360deg)`,
      position: "relative",
    };
  }, [easyPct, mediumPct]);

  return (
    <div className="page">
      <h1>Integrations</h1>
      <Card title="GitHub / LeetCode Connectors">
        <div className="row">
          <button className="btn" onClick={syncGithub} disabled={loading}>{loading ? "Syncing..." : "Sync GitHub"}</button>
          <button className="btn ghost" onClick={syncLeetcode} disabled={loading}>{loading ? "Syncing..." : "Sync LeetCode"}</button>
          <button className="btn ghost" onClick={loadOverview} disabled={loading}>Refresh Data</button>
        </div>
        {status ? <p className="muted" style={{ marginTop: 10 }}>{status}</p> : null}
      </Card>

      <div className="grid-2">
        <Card title="LeetCode Snapshot">
          {!lc && <p className="muted">No data yet. Save profile link in Settings and click Sync LeetCode.</p>}
          {lc && (
            <div className="stack">
              <div className="row" style={{ alignItems: "center", gap: 12 }}>
                {lc.avatar_url ? <img src={lc.avatar_url} alt="leetcode-avatar" style={{ width: 60, height: 60, borderRadius: 999 }} /> : null}
                <div>
                  <strong>{lc.name || lc.username}</strong>
                  <div className="muted">@{lc.username}</div>
                  <a href={lc.profile_url} target="_blank" rel="noreferrer">Open LeetCode Profile</a>
                </div>
              </div>

              <div style={donutStyle}>
                <div style={{
                  position: "absolute",
                  top: "50%",
                  left: "50%",
                  transform: "translate(-50%, -50%)",
                  width: 94,
                  height: 94,
                  borderRadius: "50%",
                  background: "#fff",
                  display: "flex",
                  alignItems: "center",
                  justifyContent: "center",
                  flexDirection: "column",
                }}>
                  <strong>{lcTotal}</strong>
                  <small className="muted">Solved</small>
                </div>
              </div>

              <div className="row" style={{ justifyContent: "space-between" }}>
                <span>Easy: {lcBreakdown.easy} ({easyPct}%)</span>
                <span>Medium: {lcBreakdown.medium} ({mediumPct}%)</span>
                <span>Hard: {lcBreakdown.hard} ({hardPct}%)</span>
              </div>
              <div className="row" style={{ justifyContent: "space-between" }}>
                <span>Ranking: {lc.ranking ?? "N/A"}</span>
                <span>Reputation: {lc.reputation ?? "N/A"}</span>
              </div>
            </div>
          )}
        </Card>

        <Card title="GitHub Snapshot">
          {!gh && <p className="muted">No data yet. Save profile link in Settings and click Sync GitHub.</p>}
          {gh && (
            <div className="stack">
              <div className="row" style={{ alignItems: "center", gap: 12 }}>
                {gh.avatar_url ? <img src={gh.avatar_url} alt="github-avatar" style={{ width: 60, height: 60, borderRadius: 999 }} /> : null}
                <div>
                  <strong>{gh.name || gh.username}</strong>
                  <div className="muted">@{gh.username}</div>
                  <a href={gh.profile_url} target="_blank" rel="noreferrer">Open GitHub Profile</a>
                </div>
              </div>
              <div className="row" style={{ justifyContent: "space-between" }}>
                <span>Followers: {gh.followers ?? 0}</span>
                <span>Following: {gh.following ?? 0}</span>
                <span>Public Repos: {gh.public_repos ?? 0}</span>
              </div>
              <strong>Top Repositories</strong>
              <ul className="list">
                {repos.map((repo) => (
                  <li key={repo.full_name || repo.name}>
                    <a href={repo.url} target="_blank" rel="noreferrer">{repo.full_name || repo.name}</a>
                    {" "}- ⭐ {repo.stars ?? 0} - {repo.language || "Unknown"}
                  </li>
                ))}
              </ul>
            </div>
          )}
        </Card>
      </div>
    </div>
  );
}
