import { useEffect, useState } from "react";
import { useTranslation } from "react-i18next";
import { Link } from "react-router-dom";
import { api } from "../api/client";
import { currentLang, pick } from "../utils/localize";

export default function TopicList({ category, title, subtitle, basePath }) {
  const { t, i18n } = useTranslation();
  const lang = currentLang(i18n.language);
  const [topics, setTopics] = useState([]);
  const [status, setStatus] = useState("loading");

  useEffect(() => {
    setStatus("loading");
    api
      .get("/api/topics", { params: { category } })
      .then((res) => {
        setTopics(res.data);
        setStatus("ready");
      })
      .catch(() => setStatus("error"));
  }, [category]);

  return (
    <div className="page">
      <div className="page-header-row">
        <div>
          <h1>{title}</h1>
          <p className="subtitle">{subtitle}</p>
        </div>
        <Link to={`${basePath}/flashcards`} className="study-btn">
          🗂 {t("flashcards.studyButton")}
        </Link>
      </div>

      {status === "loading" && <p>{t("common.loading")}</p>}
      {status === "error" && <p>{t("common.error")}</p>}

      <div className="topic-grid">
        {topics.map((topic) => (
          <Link key={topic.id} to={`${basePath}/${topic.slug}`} className="card topic-card">
            <h3>{pick(topic, "title", lang)}</h3>
            <p>{pick(topic, "summary", lang)}</p>
            <span className="link">{t("common.readMore")} →</span>
          </Link>
        ))}
      </div>
    </div>
  );
}
