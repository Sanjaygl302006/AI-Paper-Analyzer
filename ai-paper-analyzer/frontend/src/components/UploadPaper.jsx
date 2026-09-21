import { useState } from "react";
import { uploadPaper } from "../api/client";

export default function UploadPaper({ onUploaded }) {
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!file) return;
    setLoading(true);
    setError("");
    try {
      const { data } = await uploadPaper(file);
      onUploaded(data);
      setFile(null);
    } catch (err) {
      setError(err?.response?.data?.detail || "Upload failed");
    } finally {
      setLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} style={{ marginBottom: "1.5rem" }}>
      <input
        type="file"
        accept="application/pdf"
        onChange={(e) => setFile(e.target.files[0])}
      />
      <button type="submit" disabled={!file || loading} style={{ marginLeft: "0.5rem" }}>
        {loading ? "Uploading..." : "Upload Paper"}
      </button>
      {error && <p style={{ color: "red" }}>{error}</p>}
    </form>
  );
}
