import { useEffect, useState } from "react";
import { useTranslation } from "react-i18next";
import { api } from "../api/client";
import { currentLang, pick } from "../utils/localize";

const DIFFICULTIES = ["all", "junior", "mid", "senior"];

export default function InterviewPrep() {
  const { t, i18n } = useTranslation();
  const lang = currentLang(i18n.language);
  const [questions, setQuestions] = useState([]);
  const [status, setStatus] = useState("loading");
  const [difficulty, setDifficulty] = useState("all");
  const [openId, setOpenId] = useState(null);

  useEffect(() => {
    setStatus("loading");
    const params = difficulty === "all" ? {} : { difficulty };
    api
      .get("/api/interview-questions", { params })
      .then((res) => {
        setQuestions(res.data);
        setStatus("ready");
      })
      .catch(() => setStatus("error"));
  }, [difficulty]);

  return (
    <div className="page">
      <h1>{t("interview.title")}</h1>
      <p className="subtitle">{t("interview.subtitle")}</p>

      <div className="filter-row">
        {DIFFICULTIES.map((d) => (
          <button
            key={d}
            className={d === difficulty ? "filter-btn active" : "filter-btn"}
            onClick={() => setDifficulty(d)}
          >
            {t(`interview.${d}`)}
          </button>
        ))}
      </div>

      {status === "loading" && <p>{t("common.loading")}</p>}
      {status === "error" && <p>{t("common.error")}</p>}

      <div className="qa-list">
        {questions.map((q) => {
          const isOpen = openId === q.id;
          return (
            <div key={q.id} className="card qa-item">
              <button className="qa-question" onClick={() => setOpenId(isOpen ? null : q.id)}>
                <span className={`tag tag-${q.difficulty}`}>{t(`interview.${q.difficulty}`)}</span>
                {pick(q, "question", lang)}
              </button>
              {isOpen && (
                <div className="qa-answer">
                  <p>{pick(q, "answer", lang)}</p>
                  {pick(q, "real_world_example", lang) && (
                    <div className="example-block">
                      <span className="badge">{t("common.realWorldExample")}</span>
                      <p>{pick(q, "real_world_example", lang)}</p>
                    </div>
                  )}
                </div>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
}
