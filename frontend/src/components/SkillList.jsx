function normalizeSkill(skill) {
  if (typeof skill === "string") {
    return { name: skill, category: "" };
  }

  return skill;
}

function SkillList({ title, description, skills, emptyText, variant = "neutral" }) {
  const normalizedSkills = skills.map(normalizeSkill);

  return (
    <section className={`skill-panel ${variant}`}>
      <div className="panel-title-row">
        <div>
          <p className="section-kicker">{normalizedSkills.length} item</p>
          <h2>{title}</h2>
        </div>
      </div>
      {description ? <p className="panel-description">{description}</p> : null}

      {normalizedSkills.length ? (
        <div className="skill-chips">
          {normalizedSkills.map((skill) => (
            <span className="skill-chip" key={`${title}-${skill.name}`}>
              {skill.name}
              {skill.category ? <small>{skill.category}</small> : null}
            </span>
          ))}
        </div>
      ) : (
        <p className="empty-copy">{emptyText}</p>
      )}
    </section>
  );
}

export default SkillList;
