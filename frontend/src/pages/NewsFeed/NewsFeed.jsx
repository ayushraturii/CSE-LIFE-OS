import { useEffect, useState } from "react";
import Card from "../../components/Card";
import { useAuth } from "../../context/AuthContext";
import { newsService } from "../../services/endpoints";

export default function NewsFeed() {
  const { token } = useAuth();
  const [articles, setArticles] = useState([]);
  const [queryUsed, setQueryUsed] = useState("");
  const [sourceMode, setSourceMode] = useState("");
  const [topicsUsed, setTopicsUsed] = useState([]);

  useEffect(() => {
    newsService.list(token).then((d) => {
      setArticles(d.articles || []);
      setQueryUsed(d.query_used || "");
      setSourceMode(d.source_mode || "");
      setTopicsUsed(d.topics_used || []);
    });
  }, []);

  return (
    <div className="page">
      <h1>News Feed</h1>
      {sourceMode && <p className="muted">Mode: {sourceMode}</p>}
      {topicsUsed.length > 0 && <p className="muted">Topics: {topicsUsed.join(", ")}</p>}
      {queryUsed && <p className="muted">AI query: {queryUsed}</p>}
      <div className="grid-2">
        {articles.map((a, idx) => (
          <Card key={idx} title={a.title}>
            <p>{a.description}</p>
            {a.topic && <p className="muted">Topic: {a.topic}</p>}
            <a href={a.url} target="_blank" rel="noreferrer">Read from {a.source}</a>
          </Card>
        ))}
      </div>
    </div>
  );
}
