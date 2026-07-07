import { useEffect, useState } from "react";
import { useTranslation } from "react-i18next";
import { Link } from "react-router-dom";
import { api } from "../api/client";
import { currentLang, pick } from "../utils/localize";
import { markLearned } from "../utils/progress";

function toCards(items, source, lang) {
  if (source === "interview") {
    return items.map((q) => ({
      key: `question:${q.id}`,
      front: pick(q, "question", lang),
      theory: pick(q, "answer", lang),
      example: pick(q, "real_world_example", lang),
    }));
  }
  return items.map((topic) => ({
    key: `topic:${topic.slug}`,
    front: pick(topic, "title", lang),
    theory: pick(topic, "content", lang),
    example: pick(topic, "real_world_example", lang),
  }));
}

export default function FlashcardStudy({ source, category, basePath }) {
  const { t, i18n } = useTranslation();
  const lang = currentLang(i18n.language);
  const [items, setItems] = useState([]);
  const [status, setStatus] = useState("loading");
  const [index, setIndex] = useState(0);
  const [flipped, setFlipped] = useState(false);

  useEffect(() => {
    setStatus("loading");
    setIndex(0);
    setFlipped(false);
    const request =
      source === "interview"
        ? api.get("/api/interview-questions")
        : api.get("/api/topics", { params: { category } });
    request
      .then((res) => {
        setItems(res.data);
        setStatus("ready");
      })
      .catch(() => setStatus("error"));
  }, [source, category]);

  const cards = toCards(items, source, lang);
  const current = cards[index];

  function handleNext(learned) {
    if (learned) markLearned(current.key);
    setFlipped(false);
    setIndex((i) => i + 1);
  }

  if (status === "loading") return <div className="page">{t("common.loading")}</div>;
  if (status === "error") return <div className="page">{t("common.error")}</div>;

  return (
    <div className="page flashcard-page">
      <Link to={basePath} className="link back-link">
        ← {t("common.back")}
      </Link>
      <h1>{t("flashcards.studyButton")}</h1>

      {current ? (
        <>
          <div
            className={flipped ? "flashcard flipped" : "flashcard"}
            onClick={() => setFlipped((f) => !f)}
          >
            <div className="flashcard-inner">
              <div className="flashcard-face flashcard-front">
                <p>{current.front}</p>
              </div>
              <div className="flashcard-face flashcard-back">
                <span className="flashcard-back-label">{t("flashcards.theory")}</span>
                <p className="flashcard-theory">{current.theory}</p>
                {current.example && (
                  <div className="flashcard-example">
                    <span className="badge">{t("common.realWorldExample")}</span>
                    <p>{current.example}</p>
                  </div>
                )}
              </div>
            </div>
          </div>

          <div className="flashcard-actions">
            <button
              className="flashcard-btn flashcard-btn-repeat"
              onClick={(e) => {
                e.stopPropagation();
                handleNext(false);
              }}
            >
              ❌ {t("flashcards.repeat")}
            </button>
            <button
              className="flashcard-btn flashcard-btn-learned"
              onClick={(e) => {
                e.stopPropagation();
                handleNext(true);
              }}
            >
              ✅ {t("progress.markLearned")}
            </button>
          </div>

          <p className="flashcard-progress">
            {index + 1} / {cards.length}
          </p>
        </>
      ) : (
        <div className="card flashcard-done">
          <p>{t("flashcards.done")}</p>
          <Link to={basePath} className="link">
            ← {t("common.back")}
          </Link>
        </div>
      )}
    </div>
  );
}
