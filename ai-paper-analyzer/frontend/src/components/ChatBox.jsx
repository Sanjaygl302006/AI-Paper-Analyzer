import { useEffect, useState } from "react";
import { askQuestion, getChatHistory } from "../api/client";

export default function ChatBox({ paperId }) {
  const [messages, setMessages] = useState([]);
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    getChatHistory(paperId).then(({ data }) => setMessages(data)).catch(() => {});
  }, [paperId]);

  const handleAsk = async (e) => {
    e.preventDefault();
    if (!question.trim()) return;
    setLoading(true);
    const q = question;
    setQuestion("");
    try {
      const { data } = await askQuestion(paperId, q);
      setMessages((prev) => [...prev, { question: data.question, answer: data.answer }]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ marginTop: "1.5rem", borderTop: "1px solid #eee", paddingTop: "1rem" }}>
      <h4>Ask about this paper</h4>
      <div style={{ maxHeight: 300, overflowY: "auto", marginBottom: "0.75rem" }}>
        {messages.map((m, i) => (
          <div key={i} style={{ marginBottom: "0.75rem" }}>
            <p style={{ fontWeight: 600 }}>Q: {m.question}</p>
            <p>A: {m.answer}</p>
          </div>
        ))}
      </div>
      <form onSubmit={handleAsk}>
        <input
          type="text"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder="e.g. What dataset did they use?"
          style={{ width: "70%" }}
        />
        <button type="submit" disabled={loading} style={{ marginLeft: "0.5rem" }}>
          {loading ? "Asking..." : "Ask"}
        </button>
      </form>
    </div>
  );
}
