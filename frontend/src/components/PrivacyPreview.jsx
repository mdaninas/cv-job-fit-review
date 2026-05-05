const PII_LABELS = {
  email: "Email",
  phone: "Phone",
  linkedin: "LinkedIn",
  github: "GitHub",
  website: "URL",
  address_line: "Address",
  national_id: "ID",
};

function PrivacyPreview({ preview, piiSummary }) {
  const detectedItems = Object.entries(piiSummary).filter(([, value]) => value > 0);

  return (
    <section className="privacy-panel">
      <div className="panel-title-row">
        <div>
          <p className="section-kicker">Preview</p>
          <h2>CV disamarkan</h2>
        </div>
      </div>

      <div className="pii-summary">
        {detectedItems.length ? (
          detectedItems.map(([key, value]) => (
            <span key={key}>
              {PII_LABELS[key] || key}: <strong>{value}</strong>
            </span>
          ))
        ) : (
          <span>Tidak ada data kontak terdeteksi.</span>
        )}
      </div>

      <pre className="masked-preview">{preview}</pre>
    </section>
  );
}

export default PrivacyPreview;
