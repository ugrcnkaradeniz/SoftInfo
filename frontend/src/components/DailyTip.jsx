import { useEffect, useState } from "react";
import { useTranslation } from "react-i18next";
import { Link } from "react-router-dom";
import { api } from "../api/client";
import { currentLang, pick } from "../utils/localize";

export default function DailyTip() {
  const { t, i18n } = useTranslation();
  const lang = currentLang(i18n.language);
  const [tip, setTip] = useState(null);
  const [error, setError] = useState(false);

  useEffect(() => {
    api
      .get("/api/daily-tip")
      .then((res) => setTip(res.data))
      .catch(() => setError(true));
  }, []);

  if (error) return null;
  if (!tip) return <div className="daily-tip card">{t("common.loading")}</div>;

  const detailPath = tip.category === "istqb" ? `/istqb/${tip.slug}` : `/soft-skills/${tip.slug}`;

  return (
    <div className="daily-tip card">
      <span className="badge">{t("home.dailyTipTitle")}</span>
      <h3>{pick(tip, "title", lang)}</h3>
      <p>{pick(tip, "summary", lang)}</p>
      <Link to={detailPath} className="link">
        {t("common.readMore")} →
      </Link>
    </div>
  );
}
