import { useEffect, useState } from "react";
import Card from "../../components/Card";
import { useAuth } from "../../context/AuthContext";
import { courseService } from "../../services/endpoints";

export default function Courses() {
  const { token } = useAuth();
  const [courses, setCourses] = useState([]);
  const [courseName, setCourseName] = useState("");
  const [selected, setSelected] = useState("");
  const [rawText, setRawText] = useState("Unit 1 Arrays\nUnit 2 Trees\nUnit 3 Graphs and DP");
  const [topics, setTopics] = useState([]);

  async function load() {
    const data = await courseService.list(token);
    setCourses(data.courses || []);
  }

  useEffect(() => { load(); }, []);

  async function addCourse() {
    if (!courseName.trim()) return;
    await courseService.create(token, { name: courseName, code: "", semester: "" });
    setCourseName("");
    await load();
  }

  async function parseSyllabus() {
    if (!selected) return;
    await courseService.parseSyllabus(token, { course_id: selected, raw_text: rawText });
    const data = await courseService.topics(token, selected);
    setTopics(data.topics || []);
  }

  return (
    <div className="page">
      <h1>Courses & Syllabus</h1>
      <Card title="Create Course">
        <div className="row">
          <input value={courseName} onChange={(e) => setCourseName(e.target.value)} placeholder="Course name" />
          <button className="btn" onClick={addCourse}>Create</button>
        </div>
      </Card>
      <Card title="Syllabus Parser (Text Input)">
        <div className="stack">
          <select value={selected} onChange={(e) => setSelected(e.target.value)}>
            <option value="">Select course</option>
            {courses.map((c) => <option key={c.id || c._id} value={c.id || c._id}>{c.name}</option>)}
          </select>
          <textarea className="input-area" value={rawText} onChange={(e) => setRawText(e.target.value)} />
          <button className="btn" onClick={parseSyllabus}>Parse & Save Topics</button>
        </div>
      </Card>
      <Card title="Extracted Topics">
        <ul className="list">
          {topics.map((t) => <li key={t.id || t._id}>{t.title} [{t.difficulty}] - {t.estimated_hours}h</li>)}
        </ul>
      </Card>
    </div>
  );
}
