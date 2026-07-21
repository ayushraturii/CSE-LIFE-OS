import { useEffect, useMemo, useState } from "react";
import Card from "../../components/Card";
import { useAuth } from "../../context/AuthContext";
import { chatService } from "../../services/endpoints";

export default function AIChat() {
  const { token } = useAuth();
  const [message, setMessage] = useState("");
  const [messages, setMessages] = useState([]);

  useEffect(() => {
    async function loadHistory() {
      const data = await chatService.history(token, 12);
      const mapped = (data.chats || [])
        .slice()
        .reverse()
        .flatMap((c) => ([
          { role: "user", content: c.message },
          { role: "assistant", content: c.response },
        ]));
      setMessages(mapped);
    }
    loadHistory();
  }, [token]);

  const suggestion = useMemo(() => {
    if (!messages.length) return "Ask: create a 7-day plan for DSA + projects";
    return "Ask follow-up: convert this into daily 90-minute blocks.";
  }, [messages]);

  const send = async () => {
    if (!message.trim()) return;
    const userMsg = { role: "user", content: message };
    setMessages((prev) => [...prev, userMsg]);
    setMessage("");
    const res = await chatService.ask(token, userMsg.content);
    setMessages((prev) => [...prev, { role: "assistant", content: res.response }]);
  };

  return (
    <div className="page">
      <h1>AI Assistant</h1>
      <Card title="Context-aware Chatbot" right={<small>{suggestion}</small>}>
        <div className="chat-box">
          {messages.map((m, idx) => <div key={idx} className={`bubble ${m.role}`}>{m.content}</div>)}
        </div>
        <div className="row">
          <input value={message} onChange={(e) => setMessage(e.target.value)} placeholder="Ask planning, DSA, interview, focus..." />
          <button className="btn" onClick={send}>Send</button>
        </div>
      </Card>
    </div>
  );
}
