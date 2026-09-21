import { BrowserRouter, Routes, Route } from "react-router-dom";
import Dashboard from "./pages/Dashboard";
import PaperDetail from "./pages/PaperDetail";

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Dashboard />} />
        <Route path="/paper/:id" element={<PaperDetail />} />
      </Routes>
    </BrowserRouter>
  );
}
