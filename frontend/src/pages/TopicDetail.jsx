import { useEffect, useState } from "react";
import { useTranslation } from "react-i18next";
import { Link, useParams } from "react-router-dom";
import { api } from "../api/client";
import { currentLang, pick } from "../utils/localize";
import { isLearned, markLearned, unmarkLearned } from "../utils/progress";

export default function TopicDetail({ backPath }) {
  const { t, i18n } = useTranslation();
  const lang = currentLang(i18n.language);
  const { slug } = useParams();
  const [topic, setTopic] = useState(null);
  const [status, setStatus] = useState("loading");
  const [learned, setLearned] = useState(false);

  useEffect(() => {
    setStatus("loading");
    api
      .get(`/api/topics/${slug}`)
      .then((res) => {
        setTopic(res.data);
        setStatus("ready");
        setLearned(isLearned(`topic:${slug}`));
      })
      .catch(() => setStatus("error"));
  }, [slug]);

  function toggleLearned() {
    const key = `topic:${slug}`;
    if (learned) {
      unmarkLearned(key);
    } else {
      markLearned(key);
    }
    setLearned(!learned);
  }

  if (status === "loading") return <div className="page">{t("common.loading")}</div>;
  if (status === "error" || !topic) return <div className="page">{t("common.error")}</div>;

  return (
    <div className="page">
      <Link to={backPath} className="link back-link">
        ← {t("common.back")}
      </Link>
      <h1>{pick(topic, "title", lang)}</h1>
      <p className="subtitle">{pick(topic, "summary", lang)}</p>
      <div className="content-block">{pick(topic, "content", lang)}</div>

      {pick(topic, "real_world_example", lang) && (
        <div className="card example-block">
          <span className="badge">{t("common.realWorldExample")}</span>
          <p>{pick(topic, "real_world_example", lang)}</p>
        </div>
      )}

      <button className={learned ? "learn-btn active" : "learn-btn"} onClick={toggleLearned}>
        {learned ? `✓ ${t("progress.learned")}` : t("progress.markLearned")}
      </button>
    </div>
  );
}
