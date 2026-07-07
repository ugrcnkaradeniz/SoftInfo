import { useEffect, useState } from "react";
import { useTranslation } from "react-i18next";
import { Link, useSearchParams } from "react-router-dom";
import { api } from "../api/client";
import { currentLang, pick } from "../utils/localize";
import { isLearned, markLearned, unmarkLearned } from "../utils/progress";

const DIFFICULTIES = ["all", "junior", "mid", "senior"];

export default function InterviewPrep() {
  const { t, i18n } = useTranslation();
  const lang = currentLang(i18n.language);
  const [searchParams] = useSearchParams();
  const [questions, setQuestions] = useState([]);
  const [status, setStatus] = useState("loading");
  const [difficulty, setDifficulty] = useState("all");
  const [openId, setOpenId] = useState(() => {
    const raw = searchParams.get("q");
    return raw ? Number(raw) : null;
  });
  const [learnedIds, setLearnedIds] = useState(() => new Set());

  useEffect(() => {
    setStatus("loading");
    const params = difficulty === "all" ? {} : { difficulty };
    api
      .get("/api/interview-questions", { params })
      .then((res) => {
        setQuestions(res.data);
        setStatus("ready");
        setLearnedIds(new Set(res.data.filter((q) => isLearned(`question:${q.id}`)).map((q) => q.id)));
      })
      .catch(() => setStatus("error"));
  }, [difficulty]);

  function toggleOpen(id) {
    setOpenId((current) => (current === id ? null : id));
  }

  function toggleLearned(id) {
    const key = `question:${id}`;
    setLearnedIds((current) => {
      const next = new Set(current);
      if (next.has(id)) {
        unmarkLearned(key);
        next.delete(id);
      } else {
        markLearned(key);
        next.add(id);
      }
      return next;
    });
  }

  return (
    <div className="page">
      <div className="page-header-row">
        <div>
          <h1>{t("interview.title")}</h1>
          <p className="subtitle">{t("interview.subtitle")}</p>
        </div>
        <Link to="/interview-prep/flashcards" className="study-btn">
          🗂 {t("flashcards.studyButton")}
        </Link>
      </div>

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
              <button className="qa-question" onClick={() => toggleOpen(q.id)}>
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
                  <button
                    className={learnedIds.has(q.id) ? "learn-btn active" : "learn-btn"}
                    onClick={() => toggleLearned(q.id)}
                  >
                    {learnedIds.has(q.id) ? `✓ ${t("progress.learned")}` : t("progress.markLearned")}
                  </button>
                </div>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
}
