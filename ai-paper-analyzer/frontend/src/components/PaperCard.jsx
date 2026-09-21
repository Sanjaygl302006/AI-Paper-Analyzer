import { Link } from "react-router-dom";

export default function PaperCard({ paper }) {
  return (
    <div style={{ border: "1px solid #ddd", borderRadius: 8, padding: "1rem", marginBottom: "0.75rem" }}>
      <h3 style={{ margin: 0 }}>
        <Link to={`/paper/${paper.id}`}>{paper.title}</Link>
      </h3>
      <p style={{ color: "#666", margin: "0.25rem 0" }}>{paper.authors}</p>
      {paper.upload_date && (
        <small style={{ color: "#999" }}>
          Uploaded {new Date(paper.upload_date).toLocaleDateString()}
        </small>
      )}
    </div>
  );
}
