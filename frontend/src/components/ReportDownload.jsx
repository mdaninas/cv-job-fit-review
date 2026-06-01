function DownloadIcon() {
  return (
    <svg viewBox="0 0 24 24" aria-hidden="true" className="button-icon">
      <path d="M12 3v12" />
      <path d="m7 10 5 5 5-5" />
      <path d="M5 21h14" />
    </svg>
  );
}

export default function ReportDownload({ reportMarkdown, filename }) {
  function handleDownload() {
    const blob = new Blob([reportMarkdown], { type: "text/markdown;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const link = document.createElement("a");
    const safeName = filename
      .replace(/\.pdf$/i, "")
      .replace(/[^a-z0-9-_]+/gi, "-")
      .toLowerCase();

    link.href = url;
    link.download = `${safeName || "careerfit"}-report.md`;
    document.body.appendChild(link);
    link.click();
    link.remove();
    URL.revokeObjectURL(url);
  }

  return (
    <div className="download-row">
      <p>Unduh laporan lengkap dalam format Markdown</p>
      <button type="button" className="download-button" onClick={handleDownload}>
        <DownloadIcon />
        Unduh Laporan
      </button>
    </div>
  );
}
