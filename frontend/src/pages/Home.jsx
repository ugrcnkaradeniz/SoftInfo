import { useEffect, useState } from "react";
import { useTranslation } from "react-i18next";
import { Link } from "react-router-dom";
import DailyTip from "../components/DailyTip";
import { api } from "../api/client";
import { getLearnedCount, PROGRESS_CHANGED_EVENT } from "../utils/progress";

export default function Home() {
  const { t } = useTranslation();
  const [total, setTotal] = useState(null);
  const [learned, setLearned] = useState(getLearnedCount());

  useEffect(() => {
    Promise.all([
      api.get("/api/topics", { params: { category: "istqb" } }),
      api.get("/api/topics", { params: { category: "soft_skills" } }),
      api.get("/api/interview-questions"),
    ])
      .then(([istqb, softSkills, questions]) => {
        setTotal(istqb.data.length + softSkills.data.length + questions.data.length);
      })
      .catch(() => setTotal(null));
  }, []);

  useEffect(() => {
    function handleProgressChanged() {
      setLearned(getLearnedCount());
    }
    window.addEventListener(PROGRESS_CHANGED_EVENT, handleProgressChanged);
    return () => window.removeEventListener(PROGRESS_CHANGED_EVENT, handleProgressChanged);
  }, []);

  const learnedCapped = total ? Math.min(learned, total) : learned;
  const percent = total ? Math.round((learnedCapped / total) * 100) : 0;

  return (
    <div className="page home-page">
      <section className="hero">
        <h1>{t("home.heroTitle")}</h1>
        <p>{t("home.heroSubtitle")}</p>
      </section>

      <DailyTip />

      <section className="category-grid">
        <Link to="/istqb" className="card category-card">
          <span className="category-icon" aria-hidden="true">📚</span>
          <span className="category-label">{t("home.categories.istqb")}</span>
        </Link>
        <Link to="/soft-skills" className="card category-card">
          <span className="category-icon" aria-hidden="true">🤝</span>
          <span className="category-label">{t("home.categories.softSkills")}</span>
        </Link>
        <Link to="/interview-prep" className="card category-card">
          <span className="category-icon" aria-hidden="true">💻</span>
          <span className="category-label">{t("home.categories.interview")}</span>
          <span className="category-sublabel">{t("home.categories.interviewSub")}</span>
        </Link>
      </section>

      {total !== null && (
        <section className="progress-section card">
          <div className="progress-header">
            <span>{t("home.progressLabel", { learned: learnedCapped, total })}</span>
            <span className="progress-percent">{percent}%</span>
          </div>
          <div className="progress-track">
            <div className="progress-fill" style={{ width: `${percent}%` }} />
          </div>
        </section>
      )}
    </div>
  );
}
