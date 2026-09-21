import { useEffect, useState } from "react";
import { getAnalysis, runAnalysis } from "../api/client";

export default function AnalysisView({ paperId }) {
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const fetchAnalysis = async () => {
    try {
      const { data } = await getAnalysis(paperId);
      setAnalysis(data);
    } catch {
      setAnalysis(null);
    }
  };

  useEffect(() => {
    fetchAnalysis();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [paperId]);

  const handleAnalyze = async () => {
    setLoading(true);
    setError("");
    try {
      const { data } = await runAnalysis(paperId);
      setAnalysis(data);
    } catch (err) {
      setError(err?.response?.data?.detail || "Analysis failed");
    } finally {
      setLoading(false);
    }
  };

  const keyPoints = analysis ? JSON.parse(analysis.key_points || "[]") : [];
  const keywords = analysis ? JSON.parse(analysis.keywords || "[]") : [];

  return (
    <div style={{ marginTop: "1rem" }}>
      <button onClick={handleAnalyze} disabled={loading}>
        {loading ? "Analyzing..." : analysis ? "Re-run Analysis" : "Run AI Analysis"}
      </button>
      {error && <p style={{ color: "red" }}>{error}</p>}

      {analysis && (
        <div style={{ marginTop: "1rem" }}>
          <h4>Summary</h4>
          <p>{analysis.summary}</p>

          <h4>Key Points</h4>
          <ul>
            {keyPoints.map((point, i) => (
              <li key={i}>{point}</li>
            ))}
          </ul>

          <h4>Methodology</h4>
          <p>{analysis.methodology}</p>

          <h4>Keywords</h4>
          <p>{keywords.join(", ")}</p>
        </div>
      )}
    </div>
  );
}
