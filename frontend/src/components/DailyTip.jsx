import { useEffect, useState } from "react";
import { useTranslation } from "react-i18next";
import { Link } from "react-router-dom";
import { api } from "../api/client";
import { currentLang, pick } from "../utils/localize";
import { DAILY_TIP_CATEGORY_CHANGED_EVENT, getDailyTipCategory } from "../utils/settings";

export default function DailyTip() {
  const { t, i18n } = useTranslation();
  const lang = currentLang(i18n.language);
  const [tip, setTip] = useState(null);
  const [error, setError] = useState(false);
  const [category, setCategory] = useState(getDailyTipCategory());

  useEffect(() => {
    function handleCategoryChanged(event) {
      setCategory(event.detail);
    }
    window.addEventListener(DAILY_TIP_CATEGORY_CHANGED_EVENT, handleCategoryChanged);
    return () => window.removeEventListener(DAILY_TIP_CATEGORY_CHANGED_EVENT, handleCategoryChanged);
  }, []);

  useEffect(() => {
    setTip(null);
    setError(false);
    const params = category === "mixed" ? {} : { category };
    api
      .get("/api/daily-tip", { params })
      .then((res) => setTip(res.data))
      .catch(() => setError(true));
  }, [category]);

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
