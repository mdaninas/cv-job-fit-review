function ScoreCard({ match, totals }) {
  const score = Math.round(match.overall_score);
  const scoreTone = score >= 75 ? "strong" : score >= 45 ? "medium" : "low";

  return (
    <section className={`score-panel ${scoreTone}`}>
      <div className="score-header">
        <div>
          <p className="section-kicker">Hasil</p>
          <h2>Skor CV</h2>
        </div>
        <strong className="score-value">{score}%</strong>
      </div>

      <div className="score-bar" aria-label={`Skor CV ${score} persen`}>
        <span style={{ width: `${score}%` }} />
      </div>

      <p className="score-explanation">{match.explanation}</p>

      <div className="metric-grid">
        <div>
          <span>Kecocokan teks</span>
          <strong>{match.text_similarity_score}%</strong>
        </div>
        <div>
          <span>Cakupan skill</span>
          <strong>{match.skill_coverage_score}%</strong>
        </div>
        <div>
          <span>Cocok</span>
          <strong>{totals.matched}</strong>
        </div>
        <div>
          <span>Gap</span>
          <strong>{totals.missing}</strong>
        </div>
      </div>
    </section>
  );
}

export default ScoreCard;
