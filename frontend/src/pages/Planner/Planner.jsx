import { useEffect, useState } from "react";
import Card from "../../components/Card";
import { useAuth } from "../../context/AuthContext";
import { plannerService } from "../../services/endpoints";

export default function Planner() {
  const { token } = useAuth();
  const [today, setToday] = useState({ date: "", items: [] });
  const [weekly, setWeekly] = useState([]);

  async function load() {
    const [t, w] = await Promise.all([plannerService.today(token), plannerService.weekly(token)]);
    setToday(t.plan || { date: "", items: [] });
    setWeekly(w.plans || []);
  }

  useEffect(() => { load(); }, []);

  async function generate() {
    await plannerService.generate(token, {});
    await load();
  }

  return (
    <div className="page">
      <h1>Planner</h1>
      <Card title="Today's Adaptive Plan" right={<button className="btn" onClick={generate}>Generate</button>}>
        <ul className="list">
          {(today.items || []).map((item, idx) => <li key={idx}>{item.slot} - {item.title} ({item.type})</li>)}
        </ul>
      </Card>
      <Card title="Weekly Plans">
        <ul className="list">
          {weekly.map((p) => <li key={p.id || p._id}>{p.date}: {(p.items || []).length} items</li>)}
        </ul>
      </Card>
    </div>
  );
}
