import { useEffect, useMemo, useState } from "react";
import Card from "../../components/Card";
import { useAuth } from "../../context/AuthContext";
import { taskService } from "../../services/endpoints";

export default function Tasks() {
  const { token } = useAuth();
  const [tasks, setTasks] = useState([]);
  const [form, setForm] = useState({ title: "", description: "", priority: "medium", due_date: "" });
  const [statusFilter, setStatusFilter] = useState("all");
  const [query, setQuery] = useState("");
  const [editId, setEditId] = useState("");

  async function load() {
    const data = await taskService.list(token);
    setTasks(data.tasks);
  }

  useEffect(() => {
    load();
  }, []);

  const filtered = useMemo(() => {
    return tasks.filter((t) => {
      const byStatus = statusFilter === "all" ? true : t.status === statusFilter;
      const byQuery = t.title.toLowerCase().includes(query.toLowerCase());
      return byStatus && byQuery;
    });
  }, [tasks, statusFilter, query]);

  const resetForm = () => setForm({ title: "", description: "", priority: "medium", due_date: "" });

  const submitTask = async () => {
    if (!form.title.trim()) return;
    const body = {
      title: form.title,
      description: form.description,
      priority: form.priority,
      tags: ["interactive"],
      ...(form.due_date ? { due_date: new Date(form.due_date).toISOString() } : {}),
    };

    if (editId) {
      await taskService.update(token, editId, body);
      setEditId("");
    } else {
      await taskService.create(token, body);
    }
    resetForm();
    await load();
  };

  const startEdit = (task) => {
    setEditId(task.id || task._id);
    setForm({
      title: task.title || "",
      description: task.description || "",
      priority: task.priority || "medium",
      due_date: task.due_date ? String(task.due_date).slice(0, 10) : "",
    });
  };

  const completeTask = async (taskId) => {
    await taskService.update(token, taskId, { status: "completed" });
    await load();
  };

  const deleteTask = async (taskId) => {
    await taskService.remove(token, taskId);
    await load();
  };

  return (
    <div className="page">
      <h1>Tasks</h1>
      <Card title={editId ? "Edit Task" : "Add Task"}>
        <div className="stack">
          <input value={form.title} onChange={(e) => setForm({ ...form, title: e.target.value })} placeholder="Task title" />
          <input value={form.description} onChange={(e) => setForm({ ...form, description: e.target.value })} placeholder="Task description" />
          <div className="row">
            <select value={form.priority} onChange={(e) => setForm({ ...form, priority: e.target.value })}>
              <option value="low">low</option>
              <option value="medium">medium</option>
              <option value="high">high</option>
            </select>
            <input type="date" value={form.due_date} onChange={(e) => setForm({ ...form, due_date: e.target.value })} />
            <button className="btn" onClick={submitTask}>{editId ? "Update" : "Add"}</button>
          </div>
        </div>
      </Card>

      <Card title="Task List" right={<span>{filtered.length} items</span>}>
        <div className="row">
          <input value={query} onChange={(e) => setQuery(e.target.value)} placeholder="Search tasks" />
          <select value={statusFilter} onChange={(e) => setStatusFilter(e.target.value)}>
            <option value="all">all</option>
            <option value="pending">pending</option>
            <option value="completed">completed</option>
          </select>
        </div>
        <ul className="list top-gap">
          {filtered.map((t) => (
            <li key={t.id || t._id} className="task-row">
              <div>
                <b>{t.title}</b> <small>({t.status}) [{t.priority}]</small>
                <div className="muted">{t.description || "No description"}</div>
              </div>
              <div className="row">
                <button className="btn small ghost" onClick={() => startEdit(t)}>Edit</button>
                {t.status !== "completed" && <button className="btn small" onClick={() => completeTask(t.id || t._id)}>Complete</button>}
                <button className="btn small danger" onClick={() => deleteTask(t.id || t._id)}>Delete</button>
              </div>
            </li>
          ))}
        </ul>
      </Card>
    </div>
  );
}
