import { useEffect, useState } from "react";
import { useParams, Link } from "react-router-dom";
import { getPaper } from "../api/client";
import AnalysisView from "../components/AnalysisView";
import ChatBox from "../components/ChatBox";

export default function PaperDetail() {
  const { id } = useParams();
  const [paper, setPaper] = useState(null);

  useEffect(() => {
    getPaper(id).then(({ data }) => setPaper(data));
  }, [id]);

  if (!paper) return <p style={{ textAlign: "center" }}>Loading...</p>;

  return (
    <div style={{ maxWidth: 700, margin: "2rem auto", fontFamily: "sans-serif" }}>
      <Link to="/">&larr; Back to Dashboard</Link>
      <h1>{paper.title}</h1>
      <p style={{ color: "#666" }}>{paper.authors}</p>
      <h4>Abstract</h4>
      <p>{paper.abstract}</p>

      <AnalysisView paperId={paper.id} />
      <ChatBox paperId={paper.id} />
    </div>
  );
}
