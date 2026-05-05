function DownloadIcon() {
  return (
    <svg viewBox="0 0 24 24" aria-hidden="true" className="button-icon">
      <path d="M12 3v12" />
      <path d="m7 10 5 5 5-5" />
      <path d="M5 21h14" />
    </svg>
  );
}

function ReportDownload({ reportMarkdown, filename }) {
  function handleDownload() {
    const blob = new Blob([reportMarkdown], { type: "text/markdown;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");
    const safeName = filename.replace(/\.pdf$/i, "").replace(/[^a-z0-9-_]+/gi, "-").toLowerCase();

    link.href = url;
    link.download = `${safeName || "careerfit"}-report.md`;
    document.body.appendChild(link);
    link.click();
    link.remove();
    URL.revokeObjectURL(url);
  }

  return (
    <section className="download-panel">
      <div>
        <p className="section-kicker">Laporan</p>
        <h2>Unduh hasil</h2>
        <p>Ringkasan review CV.</p>
      </div>
      <button type="button" className="secondary-button" onClick={handleDownload}>
        <DownloadIcon />
        <span>Unduh</span>
      </button>
    </section>
  );
}

export default ReportDownload;
