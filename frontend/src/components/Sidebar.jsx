import { NavLink } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

export default function Sidebar() {
  const { logout } = useAuth();
  return (
    <aside className="sidebar">
      <h2>CSE LifeOS</h2>
      <nav>
        <NavLink to="/dashboard">Dashboard</NavLink>
        <NavLink to="/tasks">Tasks</NavLink>
        <NavLink to="/habits">Habits</NavLink>
        <NavLink to="/courses">Courses</NavLink>
        <NavLink to="/planner">Planner</NavLink>
        <NavLink to="/activity">Activity Logger</NavLink>
        <NavLink to="/roadmap">Roadmap</NavLink>
        <NavLink to="/ai-chat">AI Assistant</NavLink>
        <NavLink to="/analytics">Analytics</NavLink>
        <NavLink to="/news">News Feed</NavLink>
        <NavLink to="/integrations">Integrations</NavLink>
        <NavLink to="/settings">Settings</NavLink>
      </nav>
      <button className="btn danger" onClick={logout}>Logout</button>
    </aside>
  );
}
