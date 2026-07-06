import { useTranslation } from "react-i18next";
import { Link } from "react-router-dom";
import DailyTip from "../components/DailyTip";

export default function Home() {
  const { t } = useTranslation();

  return (
    <div className="page home-page">
      <section className="hero">
        <h1>{t("home.heroTitle")}</h1>
        <p>{t("home.heroSubtitle")}</p>
      </section>

      <DailyTip />

      <section className="quick-links">
        <Link to="/istqb" className="card link-card">
          {t("home.exploreIstqb")}
        </Link>
        <Link to="/soft-skills" className="card link-card">
          {t("home.exploreSoftSkills")}
        </Link>
        <Link to="/interview-prep" className="card link-card">
          {t("home.exploreInterview")}
        </Link>
      </section>
    </div>
  );
}
