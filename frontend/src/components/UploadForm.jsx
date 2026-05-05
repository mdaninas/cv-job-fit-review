import { useRef, useState } from "react";

function UploadIcon() {
  return (
    <svg viewBox="0 0 24 24" aria-hidden="true" className="button-icon">
      <path d="M12 16V4" />
      <path d="m7 9 5-5 5 5" />
      <path d="M5 20h14" />
    </svg>
  );
}

function Spinner() {
  return <span className="spinner" aria-hidden="true" />;
}

function UploadForm({ onAnalyze, isAnalyzing }) {
  const [file, setFile] = useState(null);
  const [jobDescription, setJobDescription] = useState("");
  const [localError, setLocalError] = useState("");
  const fileInputRef = useRef(null);

  function updateFile(nextFile) {
    setLocalError("");

    if (!nextFile) {
      setFile(null);
      return;
    }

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

    onAnalyze({ file, jobDescription });
  }

  return (
    <form className="upload-panel" onSubmit={handleSubmit}>
      <div className="form-header">
        <div>
          <p className="section-kicker">Input</p>
          <h2>CV & lowongan</h2>
        </div>
        <span className="file-limit">PDF maks. 5 MB</span>
      </div>

      <button
        type="button"
        className={`dropzone ${file ? "has-file" : ""}`}
        onClick={() => fileInputRef.current?.click()}
      >
        <UploadIcon />
        <span>{file ? file.name : "Pilih CV PDF"}</span>
        <small>{file ? `${Math.round(file.size / 1024)} KB` : "Belum ada file"}</small>
      </button>

      <input
        ref={fileInputRef}
        className="sr-only"
        type="file"
        accept="application/pdf,.pdf"
        onChange={(event) => updateFile(event.target.files?.[0])}
      />

      <label className="field-label" htmlFor="job-description">
        Deskripsi pekerjaan
      </label>
      <textarea
        id="job-description"
        value={jobDescription}
        onChange={(event) => setJobDescription(event.target.value)}
        placeholder="Paste deskripsi pekerjaan di sini."
        rows={11}
      />

      {localError ? <p className="local-error">{localError}</p> : null}

      <button className="primary-button" type="submit" disabled={isAnalyzing}>
        {isAnalyzing ? <Spinner /> : <UploadIcon />}
        <span>{isAnalyzing ? "Memproses..." : "Cek CV"}</span>
      </button>
    </form>
  );
}

export default UploadForm;
