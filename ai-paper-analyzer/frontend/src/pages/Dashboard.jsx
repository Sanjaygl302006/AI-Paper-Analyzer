import { useEffect, useState } from "react";
import UploadPaper from "../components/UploadPaper";
import PaperCard from "../components/PaperCard";
import { listPapers } from "../api/client";

export default function Dashboard() {
  const [papers, setPapers] = useState([]);

  const fetchPapers = async () => {
    const { data } = await listPapers();
    setPapers(data);
  };

  useEffect(() => {
    fetchPapers();
  }, []);

  return (
    <div style={{ maxWidth: 700, margin: "2rem auto", fontFamily: "sans-serif" }}>
      <h1>AI Paper Analyzer</h1>
      <UploadPaper onUploaded={fetchPapers} />
      <h2>Your Papers</h2>
      {papers.length === 0 && <p>No papers uploaded yet.</p>}
      {papers.map((p) => (
        <PaperCard key={p.id} paper={p} />
      ))}
    </div>
  );
}
