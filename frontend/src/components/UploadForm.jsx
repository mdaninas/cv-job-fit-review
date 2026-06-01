import { useRef, useState } from "react";

function UploadIcon() {
  return (
    <svg viewBox="0 0 24 24" aria-hidden="true" className="upload-icon">
      <path d="M12 16V4" />
      <path d="m7 9 5-5 5 5" />
      <path d="M5 20h14" />
    </svg>
  );
}

function Spinner() {
  return <span className="spinner" aria-hidden="true" />;
}

const SAMPLE_FILES = {
  high: "andi-pratama",
  medium: "sari-dewi",
  low: "rina-kusuma",
};

export default function UploadForm({ onAnalyze, isAnalyzing }) {
  const [file, setFile] = useState(null);
  const [jobDescription, setJobDescription] = useState("");
  const [roleTitle, setRoleTitle] = useState("");
  const [localError, setLocalError] = useState("");
  const fileInputRef = useRef(null);

  function updateFile(nextFile) {
    setLocalError("");
    if (!nextFile) { setFile(null); return; }

    if (nextFile.type !== "application/pdf" && !nextFile.name.toLowerCase().endsWith(".pdf")) {
      setFile(null);
      setLocalError("File harus PDF.");
      return;
    }

    if (nextFile.size > 5 * 1024 * 1024) {
      setFile(null);
      setLocalError("Ukuran file maksimal 5 MB.");
      return;
    }

    setFile(nextFile);
  }

  async function loadSample(level) {
    setLocalError("");
    try {
      const [cvRes, jdRes] = await Promise.all([
        fetch(`/sample-${level}-cv.pdf`),
        fetch(`/sample-${level}-jd.txt`),
      ]);
      if (!cvRes.ok || !jdRes.ok) throw new Error("fetch failed");

      const cvBlob = await cvRes.blob();
      const sampleFile = new File([cvBlob], `${SAMPLE_FILES[level] || "contoh"}.pdf`, {
        type: "application/pdf",
      });
      const jd = await jdRes.text();

      setFile(sampleFile);
      setJobDescription(jd);
      setRoleTitle(""); // nama posisi terisi otomatis dari deteksi backend
      onAnalyze({ file: sampleFile, jobDescription: jd, roleTitle: "" });
    } catch {
      setLocalError("Gagal memuat data contoh.");
    }
  }

  function handleSubmit(event) {
    event.preventDefault();
    setLocalError("");

    if (!file) {
      setLocalError("Pilih CV PDF terlebih dahulu.");
      return;
    }

    if (jobDescription.trim().length < 40) {
      setLocalError("Job description perlu minimal 40 karakter.");
      return;
    }

    onAnalyze({ file, jobDescription, roleTitle: roleTitle.trim() });
  }

  return (
    <form className="upload-panel" onSubmit={handleSubmit}>
      <div className="form-header">
        <div>
          <p className="section-kicker">Input</p>
          <h2>CV & Lowongan</h2>
        </div>
        <span className="file-badge">PDF maks. 5 MB</span>
      </div>

      <button
        type="button"
        className={`dropzone${file ? " has-file" : ""}`}
        onClick={() => fileInputRef.current?.click()}
      >
        <UploadIcon />
        <span>{file ? file.name : "Pilih CV PDF"}</span>
        <small>
          {file ? `${Math.round(file.size / 1024)} KB` : "Klik untuk memilih file"}
        </small>
      </button>

      <input
        ref={fileInputRef}
        className="sr-only"
        type="file"
        accept="application/pdf,.pdf"
        onChange={(e) => updateFile(e.target.files?.[0])}
      />

      <div className="sample-row">
        <span className="sample-label">Coba contoh</span>
        <div className="sample-chips">
          <button type="button" className="sample-chip" onClick={() => loadSample("high")} disabled={isAnalyzing}>
            Tinggi
          </button>
          <button type="button" className="sample-chip" onClick={() => loadSample("medium")} disabled={isAnalyzing}>
            Sedang
          </button>
          <button type="button" className="sample-chip" onClick={() => loadSample("low")} disabled={isAnalyzing}>
            Rendah
          </button>
        </div>
      </div>

      <label className="field-label" htmlFor="role-title">
        Nama posisi (opsional)
      </label>
      <input
        id="role-title"
        type="text"
        value={roleTitle}
        onChange={(e) => setRoleTitle(e.target.value)}
        placeholder="cth. Junior Data Analyst"
      />

      <label className="field-label" htmlFor="job-description">
        Deskripsi pekerjaan
      </label>
      <textarea
        id="job-description"
        value={jobDescription}
        onChange={(e) => setJobDescription(e.target.value)}
        placeholder="Paste deskripsi pekerjaan di sini."
        rows={10}
      />

      {localError ? <p className="local-error">{localError}</p> : null}

      <button className="primary-button" type="submit" disabled={isAnalyzing}>
        {isAnalyzing ? <Spinner /> : <UploadIcon />}
        <span>{isAnalyzing ? "Memproses..." : "Cek Kecocokan CV"}</span>
      </button>
    </form>
  );
}
