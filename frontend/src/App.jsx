import { useMemo, useState } from "react";
import { analyzeCv } from "./api";
import UploadForm from "./components/UploadForm.jsx";
import ScoreCard from "./components/ScoreCard.jsx";
import SkillList from "./components/SkillList.jsx";
import PrivacyPreview from "./components/PrivacyPreview.jsx";
import ReportDownload from "./components/ReportDownload.jsx";

function App() {
  const [result, setResult] = useState(null);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [error, setError] = useState("");

  const totals = useMemo(() => {
    if (!result) {
      return { matched: 0, missing: 0, cv: 0, job: 0 };
    }

    return {
      matched: result.match.matched_skills.length,
      missing: result.match.missing_skills.length,
      cv: result.cv_skills.length,
      job: result.job_skills.length,
    };
  }, [result]);

  async function handleAnalyze({ file, jobDescription }) {
    setIsAnalyzing(true);
    setError("");

    try {
      const payload = await analyzeCv(file, jobDescription);
      setResult(payload);
    } catch (caughtError) {
      setResult(null);
      setError(caughtError.message);
    } finally {
      setIsAnalyzing(false);
    }
  }

  return (
    <main className="app-shell">
      <header className="topbar">
        <div className="brand-row">
          <div className="brand-mark" aria-hidden="true">
            CF
          </div>
          <div>
            <p className="brand-name">CareerFit</p>
            <p className="brand-subtitle">Review CV</p>
          </div>
        </div>
      </header>

      <section className="page-heading">
        <div>
          <h1>Review CV</h1>
          <p>Upload CV PDF dan masukkan deskripsi pekerjaan.</p>
        </div>
      </section>

      <section className="workspace">
        <UploadForm onAnalyze={handleAnalyze} isAnalyzing={isAnalyzing} />

        <section className="review-panel">
          {error ? (
            <div className="status-panel error-panel" role="alert">
              <strong>Gagal diproses</strong>
              <span>{error}</span>
            </div>
          ) : null}

          {result ? (
            <div className="review-summary" aria-live="polite">
              <ScoreCard match={result.match} totals={totals} />

              <div className="summary-grid">
                <SkillList
                  title="Skill cocok"
                  skills={result.match.matched_skills}
                  emptyText="Belum ada."
                  variant="matched"
                />

                <SkillList
                  title="Skill gap"
                  skills={result.match.missing_skills}
                  emptyText="Tidak ada."
                  variant="missing"
                />
              </div>

              <ReportDownload reportMarkdown={result.report_markdown} filename={result.filename} />
            </div>
          ) : (
            <div className="empty-state">
              <div className="empty-visual" aria-hidden="true">
                <span />
                <span />
                <span />
              </div>
              <div>
                <h2>Belum ada hasil</h2>
                <p>Isi form di sebelah kiri untuk mulai.</p>
              </div>
            </div>
          )}
        </section>
      </section>

      {result ? (
        <section className="detail-grid" aria-live="polite">
          <SkillList
            title="Skill CV"
            skills={result.cv_skills}
            emptyText="Belum ada."
            variant="neutral"
          />

          <SkillList
            title="Skill lowongan"
            skills={result.job_skills}
            emptyText="Belum ada."
            variant="neutral"
          />

          <PrivacyPreview preview={result.masked_cv_preview} piiSummary={result.pii_summary} />

          <section className="recommendation-panel">
            <div>
              <p className="section-kicker">Tindak lanjut</p>
              <h2>Rencana belajar</h2>
            </div>

            <div className="learning-list">
              {result.recommendations.map((item) => (
                <article className="learning-item" key={`${item.skill}-${item.category}`}>
                  <div>
                    <h3>{item.skill}</h3>
                    <span>{item.category}</span>
                  </div>
                  <ol>
                    {item.steps.map((step) => (
                      <li key={step}>{step}</li>
                    ))}
                  </ol>
                </article>
              ))}
            </div>
          </section>
        </section>
      ) : null}
    </main>
  );
}

export default App;
