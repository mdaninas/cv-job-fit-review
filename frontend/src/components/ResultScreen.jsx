import { useState, useEffect } from "react";
import ReportDownload from "./ReportDownload.jsx";

// Count a number up from 0 to target with an ease-out curve (~650ms).
// Honors prefers-reduced-motion by jumping straight to the value.
function useCountUp(target, duration = 650) {
  const [val, setVal] = useState(0);
  useEffect(() => {
    if (typeof target !== "number" || Number.isNaN(target)) {
      setVal(target);
      return undefined;
    }
    const reduce =
      typeof window !== "undefined" &&
      window.matchMedia &&
      window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    // Snap to the final value when motion is reduced OR the tab is hidden
    // (requestAnimationFrame is paused while hidden, which would otherwise
    // leave the numbers stuck at 0 until the tab regains focus).
    if (reduce || (typeof document !== "undefined" && document.hidden)) {
      setVal(target);
      return undefined;
    }
    let raf;
    const start = performance.now();
    const tick = (now) => {
      const t = Math.min(1, (now - start) / duration);
      const eased = 1 - Math.pow(1 - t, 3);
      setVal(Math.round(target * eased));
      if (t < 1) raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(raf);
  }, [target, duration]);
  return val;
}

// Highlight backend mask tokens like [EMAIL MASKED] inside the preview text.
function renderMaskedText(text) {
  const parts = text.split(/(\[[A-Z]+ MASKED\])/g);
  return parts.map((part, i) =>
    /^\[[A-Z]+ MASKED\]$/.test(part) ? (
      <mark className="mask-token" key={i}>
        {part}
      </mark>
    ) : (
      part
    )
  );
}

const PII_META = {
  email:        { label: "Email",    n: 19 },
  phone:        { label: "Telepon",  n: 12 },
  linkedin:     { label: "LinkedIn", n: 20 },
  github:       { label: "GitHub",   n: 15 },
  website:      { label: "Website",  n: 18 },
  address_line: { label: "Alamat",   n: 16 },
  national_id:  { label: "NIK/ID",   n: 13 },
};

// Masking tokens emitted by the backend (mirror of pii_masker MASK_LABELS).
// Shown on hover so the user can see which field each redaction bar hides.
const PII_TOKEN = {
  email: "[EMAIL MASKED]",
  phone: "[PHONE MASKED]",
  linkedin: "[LINKEDIN MASKED]",
  github: "[GITHUB MASKED]",
  website: "[URL MASKED]",
  address_line: "[ADDRESS MASKED]",
  national_id: "[ID MASKED]",
};

// Prefer the real name from the top of the CV (first non-empty line);
// fall back to a tidied-up filename. Avoids ugly strings like "cv maya santoso".
function deriveCandidate(result) {
  const firstLine = (result.masked_cv_preview || "")
    .split("\n")
    .map((l) => l.trim())
    .find(Boolean);
  if (
    firstLine &&
    firstLine.length <= 40 &&
    /^[A-Za-z][A-Za-z.'\- ]+$/.test(firstLine) &&
    !/^(curriculum|resume|cv|daftar riwayat)/i.test(firstLine)
  ) {
    return firstLine;
  }
  return result.filename
    .replace(/\.pdf$/i, "")
    .replace(/[-_]+/g, " ")
    .replace(/\b(cv|resume)\b/gi, "")
    .replace(/\s+/g, " ")
    .trim()
    .replace(/\b\w/g, (c) => c.toUpperCase());
}

function transform(result, role) {
  const piiMasked = Object.values(result.pii_summary).reduce((a, b) => a + b, 0);
  const previewLines = Object.entries(result.pii_summary)
    .filter(([, count]) => count > 0)
    .slice(0, 4)
    .map(([type]) => ({
      label: PII_META[type]?.label ?? type,
      n: PII_META[type]?.n ?? 14,
      token: PII_TOKEN[type] ?? "[MASKED]",
    }));

  const candidate = deriveCandidate(result);

  return {
    candidate,
    role: role || "Posisi Tujuan",
    score: Math.round(result.match.overall_score),
    textSim: Math.round(result.match.text_similarity_score),
    skillCov: Math.round(result.match.skill_coverage_score),
    matched: result.match.matched_skills,
    missing: result.match.missing_skills,
    piiMasked,
    previewLines,
    recs: result.recommendations,
    reportMarkdown: result.report_markdown,
    filename: result.filename,
    maskedPreview: result.masked_cv_preview,
  };
}

export default function ResultScreen({ result, role }) {
  const d = transform(result, role);
  const dest = d.role.toUpperCase();
  const [showMasked, setShowMasked] = useState(false);

  const score = useCountUp(d.score);
  const textSim = useCountUp(d.textSim);
  const skillCov = useCountUp(d.skillCov);
  const piiMasked = useCountUp(d.piiMasked);

  return (
    <div className="result-screen">
      {/* Signage header */}
      <div className="sign">
        <div className="roundel">
          <div className="ring" />
          <div className="bar" />
          <div className="num">{score}%</div>
        </div>

        <div className="sign-title">
          <div className="sign-kicker">Career Line · Hasil Kecocokan</div>
          <h1 className="sign-h1">Seberapa cocok CV kamu?</h1>
        </div>

        <div className="sign-dest">
          <div className="sign-dest-label">POSISI YANG DILAMAR</div>
          <div className="sign-dest-value">
            <span className="sign-dest-arr">→</span>
            {dest}
          </div>
        </div>
      </div>

      {/* Metric tiles */}
      <div className="tiles">
        <div className="tile tile-sig">
          <div className="tile-value">
            {score}<small>%</small>
          </div>
          <div className="tile-key">Total Kecocokan</div>
        </div>
        <div className="tile">
          <div className="tile-value">
            {textSim}<small>%</small>
          </div>
          <div className="tile-key">Kemiripan Teks</div>
        </div>
        <div className="tile">
          <div className="tile-value">
            {skillCov}<small>%</small>
          </div>
          <div className="tile-key">Cakupan Skill</div>
        </div>
        <div className="tile">
          <div className="tile-value">{piiMasked}</div>
          <div className="tile-key">Data Disamarkan</div>
        </div>
      </div>

      {/* Three columns */}
      <div className="cols">
        {/* Line 1 — matched skills */}
        <div className="col-card">
          <div className="col-header">
            <span className="col-badge red">1</span>
            <span className="col-title">Skill yang Cocok</span>
            <span className="col-count">{d.matched.length} dari {d.matched.length + d.missing.length}</span>
          </div>

          <div className="line-origin">◖ Dari CV {d.candidate}</div>

          <div className="line-list red">
            {d.matched.length === 0 ? (
              <div className="station-empty" style={{ color: "var(--soft)" }}>
                Belum ada skill yang cocok
              </div>
            ) : (
              d.matched.map((s, i) => (
                <div
                  className="station"
                  key={s}
                  style={{ animationDelay: `${0.12 + Math.min(i, 9) * 0.045}s` }}
                >
                  <span className="station-dot" />
                  <span className="station-name">{s}</span>
                  <span className="station-tag">ada</span>
                </div>
              ))
            )}
          </div>
        </div>

        {/* Line 2 — missing skills */}
        <div className="col-card">
          <div className="col-header">
            <span className="col-badge blue">2</span>
            <span className="col-title">Skill yang Kurang</span>
            <span className="col-count">{d.missing.length} lagi</span>
          </div>

          <div className="line-origin">◌ Masih perlu dipelajari</div>

          <div className="line-list blue">
            {d.missing.length === 0 ? (
              <div className="station-empty" style={{ color: "var(--ok)" }}>
                ✓ Semua skill terpenuhi
              </div>
            ) : (
              d.missing.map((s, i) => (
                <div
                  className="station"
                  key={s}
                  style={{ animationDelay: `${0.12 + Math.min(i, 9) * 0.045}s` }}
                >
                  <span className="station-dot" />
                  <span className="station-name">{s}</span>
                  <span className="station-tag">belum</span>
                </div>
              ))
            )}
          </div>
        </div>

        {/* Service info */}
        <div className="col-card">
          <div className="col-header">
            <span className="col-badge ink">i</span>
            <span className="col-title">Privasi & Saran</span>
          </div>

          <div className="notice">
            <div className="notice-heading">Aman · CV Tidak Disimpan</div>
            <div className="pii-rows">
              {d.previewLines.length > 0 ? (
                d.previewLines.map((l) => (
                  <div className="pii-row" key={l.label}>
                    <span className="pii-label">{l.label}</span>
                    <span
                      className="redact-bar"
                      style={{ width: l.n * 8 + "px" }}
                      title="Disamarkan demi privasi — nilai asli tidak pernah dikirim ke server"
                    >
                      <span className="redact-token">{l.token}</span>
                    </span>
                  </div>
                ))
              ) : (
                <div className="pii-row">
                  <span
                    className="pii-label"
                    style={{ width: "auto", color: "var(--ok)", letterSpacing: ".06em" }}
                  >
                    Tidak ada data pribadi terdeteksi
                  </span>
                </div>
              )}
            </div>

            {d.maskedPreview ? (
              <>
                <button
                  type="button"
                  className="pii-toggle"
                  aria-expanded={showMasked}
                  onClick={() => setShowMasked((v) => !v)}
                >
                  {showMasked ? "▾ Sembunyikan teks" : "▸ Lihat teks tersamarkan"}
                </button>
                {showMasked ? (
                  <pre className="masked-text">{renderMaskedText(d.maskedPreview)}</pre>
                ) : null}
              </>
            ) : null}
          </div>

          {d.recs.length > 0 && (
            <div className="works">
              <div className="works-heading">Rencana Belajar</div>
              {d.recs.map((r, i) => (
                <div className="leg" key={r.skill}>
                  <span className="leg-icon">{i + 1}</span>
                  <div>
                    <div className="leg-title">{r.skill}</div>
                    <div className="leg-step">{r.steps[0]}</div>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>

      <ReportDownload reportMarkdown={d.reportMarkdown} filename={d.filename} />
    </div>
  );
}
