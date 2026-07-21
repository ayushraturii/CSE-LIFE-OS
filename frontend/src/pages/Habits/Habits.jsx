import { useEffect, useState } from "react";
import Card from "../../components/Card";
import { useAuth } from "../../context/AuthContext";
import { habitService } from "../../services/endpoints";

export default function Habits() {
  const { token } = useAuth();
  const [habits, setHabits] = useState([]);
  const [title, setTitle] = useState("");

  async function load() {
    const data = await habitService.list(token);
    setHabits(data.habits || []);
  }

  useEffect(() => { load(); }, []);

  async function addHabit() {
    if (!title.trim()) return;
    await habitService.create(token, { title, frequency: "daily", target_count: 1 });
    setTitle("");
    await load();
  }

  async function mark(id) {
    await habitService.mark(token, id);
    await load();
  }

  return (
    <div className="page">
      <h1>Habits</h1>
      <Card title="Create Habit">
        <div className="row">
          <input value={title} onChange={(e) => setTitle(e.target.value)} placeholder="e.g. 30 min coding daily" />
          <button className="btn" onClick={addHabit}>Add</button>
        </div>
      </Card>
      <Card title="Habit Streaks">
        <ul className="list">
          {habits.map((h) => (
            <li key={h.id || h._id} className="task-row">
              <span>{h.title} | streak: {h.streak || 0}</span>
              <button className="btn small" onClick={() => mark(h.id || h._id)}>Mark Done</button>
            </li>
          ))}
        </ul>
      </Card>
    </div>
  );
}
