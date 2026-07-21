import { useEffect, useState } from "react";
import Card from "../../components/Card";
import { useAuth } from "../../context/AuthContext";
import { userService } from "../../services/endpoints";

export default function Settings() {
  const { token } = useAuth();
  const [prefs, setPrefs] = useState({
    timezone: "Asia/Kolkata",
    preferred_topics: "DSA,Projects,System Design",
    daily_study_hours: 4,
    github_username: "",
    leetcode_username: "",
  });

  useEffect(() => {
    userService.me(token).then((d) => {
      const u = d.user || {};
      setPrefs({
        timezone: u.timezone || "Asia/Kolkata",
        preferred_topics: (u.preferred_topics || []).join(","),
        daily_study_hours: u.daily_study_hours || 4,
        github_username: u.github_username || "",
        leetcode_username: u.leetcode_username || "",
      });
    });
  }, [token]);

  async function save() {
    await userService.updatePreferences(token, {
      timezone: prefs.timezone,
      preferred_topics: prefs.preferred_topics.split(",").map((x) => x.trim()).filter(Boolean),
      daily_study_hours: Number(prefs.daily_study_hours || 4),
      github_username: prefs.github_username,
      leetcode_username: prefs.leetcode_username,
    });
  }

  return (
    <div className="page">
      <h1>Settings</h1>
      <Card title="Preferences">
        <div className="stack">
          <input value={prefs.timezone} onChange={(e) => setPrefs({ ...prefs, timezone: e.target.value })} placeholder="Timezone" />
          <input value={prefs.preferred_topics} onChange={(e) => setPrefs({ ...prefs, preferred_topics: e.target.value })} placeholder="Preferred topics" />
          <input type="number" value={prefs.daily_study_hours} onChange={(e) => setPrefs({ ...prefs, daily_study_hours: e.target.value })} placeholder="Daily study hours" />
          <input
            value={prefs.github_username}
            onChange={(e) => setPrefs({ ...prefs, github_username: e.target.value })}
            placeholder="GitHub profile link or username"
          />
          <input
            value={prefs.leetcode_username}
            onChange={(e) => setPrefs({ ...prefs, leetcode_username: e.target.value })}
            placeholder="LeetCode profile link or username"
          />
          <button className="btn" onClick={save}>Save Settings</button>
        </div>
      </Card>
    </div>
  );
}
