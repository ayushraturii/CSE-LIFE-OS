import { useEffect, useState } from "react";
import Card from "../../components/Card";
import { useAuth } from "../../context/AuthContext";
import { roadmapService } from "../../services/endpoints";

export default function Roadmap() {
  const { token } = useAuth();
  const [roadmap, setRoadmap] = useState(null);
  const [targetCompany, setTargetCompany] = useState("Amazon");

  async function load() {
    const data = await roadmapService.get(token);
    setRoadmap(data.roadmap);
  }

  useEffect(() => {
    load();
  }, []);

  const generate = async () => {
    const res = await roadmapService.generate(token, {
      target_company: targetCompany,
      duration_months: 6,
      current_level: "3rd year CSE",
    });
    setRoadmap({ plan: res.plan });
  };

  return (
    <div className="page">
      <h1>Roadmap</h1>
      <Card title="Generate Roadmap">
        <div className="row">
          <input value={targetCompany} onChange={(e) => setTargetCompany(e.target.value)} placeholder="Target company" />
          <button className="btn" onClick={generate}>Generate</button>
        </div>
      </Card>
      <Card title={roadmap?.plan?.title || roadmap?.target_company || "Plan"}>
        <ul className="list">
          {(roadmap?.plan?.weekly_plan || []).slice(0, 16).map((w) => (
            <li key={w.week}>Week {w.week}: {w.focus} | {w.tasks.join(", ")}</li>
          ))}
        </ul>
      </Card>
    </div>
  );
}
