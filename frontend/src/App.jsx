import { Navigate, Route, Routes } from "react-router-dom";
import { useAuth } from "./context/AuthContext";
import Sidebar from "./components/Sidebar";
import Login from "./pages/Login/Login";
import Dashboard from "./pages/Dashboard/Dashboard";
import Tasks from "./pages/Tasks/Tasks";
import Habits from "./pages/Habits/Habits";
import Courses from "./pages/Courses/Courses";
import Planner from "./pages/Planner/Planner";
import Activity from "./pages/Activity/Activity";
import Roadmap from "./pages/Roadmap/Roadmap";
import AIChat from "./pages/AIChat/AIChat";
import Analytics from "./pages/Analytics/Analytics";
import NewsFeed from "./pages/NewsFeed/NewsFeed";
import Integrations from "./pages/Integrations/Integrations";
import Settings from "./pages/Settings/Settings";

function ProtectedLayout({ children }) {
  const { token } = useAuth();
  if (!token) return <Navigate to="/login" replace />;
  return (
    <div className="app-shell">
      <Sidebar />
      <main>{children}</main>
    </div>
  );
}

export default function App() {
  const { token } = useAuth();
  return (
    <Routes>
      <Route path="/login" element={<Login />} />
      <Route path="/dashboard" element={<ProtectedLayout><Dashboard /></ProtectedLayout>} />
      <Route path="/tasks" element={<ProtectedLayout><Tasks /></ProtectedLayout>} />
      <Route path="/habits" element={<ProtectedLayout><Habits /></ProtectedLayout>} />
      <Route path="/courses" element={<ProtectedLayout><Courses /></ProtectedLayout>} />
      <Route path="/planner" element={<ProtectedLayout><Planner /></ProtectedLayout>} />
      <Route path="/activity" element={<ProtectedLayout><Activity /></ProtectedLayout>} />
      <Route path="/roadmap" element={<ProtectedLayout><Roadmap /></ProtectedLayout>} />
      <Route path="/ai-chat" element={<ProtectedLayout><AIChat /></ProtectedLayout>} />
      <Route path="/analytics" element={<ProtectedLayout><Analytics /></ProtectedLayout>} />
      <Route path="/news" element={<ProtectedLayout><NewsFeed /></ProtectedLayout>} />
      <Route path="/integrations" element={<ProtectedLayout><Integrations /></ProtectedLayout>} />
      <Route path="/settings" element={<ProtectedLayout><Settings /></ProtectedLayout>} />
      <Route path="*" element={<Navigate to={token ? "/dashboard" : "/login"} replace />} />
    </Routes>
  );
}
