import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { authService } from "../../services/endpoints";
import { useAuth } from "../../context/AuthContext";

export default function Login() {
  const navigate = useNavigate();
  const { login } = useAuth();
  const [isRegister, setIsRegister] = useState(false);
  const [form, setForm] = useState({ name: "", email: "", password: "", goal: "" });
  const [error, setError] = useState("");

  const submit = async (e) => {
    e.preventDefault();
    setError("");
    try {
      const data = isRegister
        ? await authService.register(form)
        : await authService.login({ email: form.email, password: form.password });
      login(data);
      navigate("/dashboard");
    } catch (err) {
      setError(err.message);
    }
  };

  return (
    <div className="login-page">
      <form className="login-card" onSubmit={submit}>
        <h1>CSE LifeOS</h1>
        <p>{isRegister ? "Create account" : "Sign in"}</p>
        {isRegister && <input placeholder="Name" value={form.name} onChange={(e) => setForm({ ...form, name: e.target.value })} />}
        <input placeholder="Email" value={form.email} onChange={(e) => setForm({ ...form, email: e.target.value })} />
        <input placeholder="Password" type="password" value={form.password} onChange={(e) => setForm({ ...form, password: e.target.value })} />
        {isRegister && <input placeholder="Goal" value={form.goal} onChange={(e) => setForm({ ...form, goal: e.target.value })} />}
        {error && <span className="error">{error}</span>}
        <button className="btn" type="submit">{isRegister ? "Register" : "Login"}</button>
        <button className="btn ghost" type="button" onClick={() => setIsRegister(!isRegister)}>
          {isRegister ? "Have account? Login" : "New user? Register"}
        </button>
      </form>
    </div>
  );
}
