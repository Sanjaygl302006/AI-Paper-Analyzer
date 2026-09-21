// Axios client for talking to the FastAPI backend.
import axios from "axios";

const client = axios.create({
  baseURL: "http://localhost:8000",
});

export const uploadPaper = (file) => {
  const formData = new FormData();
  formData.append("file", file);
  return client.post("/papers/upload", formData, {
    headers: { "Content-Type": "multipart/form-data" },
  });
};

export const listPapers = () => client.get("/papers/");
export const getPaper = (id) => client.get(`/papers/${id}`);
export const deletePaper = (id) => client.delete(`/papers/${id}`);

export const runAnalysis = (id) => client.post(`/analysis/${id}`);
export const getAnalysis = (id) => client.get(`/analysis/${id}`);

export const askQuestion = (id, question) =>
  client.post(`/chat/${id}`, { question });
export const getChatHistory = (id) => client.get(`/chat/${id}/history`);

export default client;
