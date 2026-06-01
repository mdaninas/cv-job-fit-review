import { useState } from "react";
import { analyzeCv } from "./api";
import CareerFitLogo from "./components/CareerFitLogo.jsx";
import ThemeToggle from "./components/ThemeToggle.jsx";
import UploadForm from "./components/UploadForm.jsx";
import ResultScreen from "./components/ResultScreen.jsx";
import LoadingScreen from "./components/LoadingScreen.jsx";

export default function App() {
  const [result, setResult] = useState(null);
  const [role, setRole] = useState("");
  const [runId, setRunId] = useState(0);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [error, setError] = useState("");

  async function handleAnalyze({ file, jobDescription, roleTitle }) {
    setIsAnalyzing(true);
    setError("");

    try {
      const payload = await analyzeCv(file, jobDescription);
      // User's typed role wins; otherwise fall back to the role detected
      // from the job description on the backend.
      setRole(roleTitle || payload.detected_role || "");
      setResult(payload);
      setRunId((id) => id + 1);
    } catch (caughtError) {
      setResult(null);
      setError(caughtError.message);
    } finally {
      setIsAnalyzing(false);
    }
  }

  return (
    <main className="app-shell">
      <header className="brand-bar">
        <CareerFitLogo size={46} />
        <div className="brand-wordmark">
          <p className="brand-name">
            Career<span className="fit">Fit</span>
          </p>
          <p className="brand-tagline">Career Transit Authority</p>
        </div>
        <ThemeToggle />
      </header>

      <div className="workspace">
        <UploadForm onAnalyze={handleAnalyze} isAnalyzing={isAnalyzing} />

        <div className="result-col">
          {error ? (
            <div className="error-panel" role="alert">
              <strong>Gagal diproses</strong>
              <span style={{ marginLeft: 8 }}>{error}</span>
            </div>
          ) : null}

          {isAnalyzing ? (
            <LoadingScreen />
          ) : result ? (
            <ResultScreen key={runId} result={result} role={role} />
          ) : (
            <div className="empty-state">
              <div className="empty-roundel" aria-hidden="true" />
              <div>
                <h2>Belum ada hasil</h2>
                <p>Isi form di sebelah kiri untuk mulai.</p>
              </div>
            </div>
          )}
        </div>
      </div>
    </main>
  );
}
