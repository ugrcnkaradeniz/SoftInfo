import { useEffect, useRef, useState } from "react";
import { useTranslation } from "react-i18next";
import { useNavigate } from "react-router-dom";
import { api } from "../api/client";
import { currentLang, pick } from "../utils/localize";

export default function SearchBar() {
  const { t, i18n } = useTranslation();
  const lang = currentLang(i18n.language);
  const navigate = useNavigate();
  const [query, setQuery] = useState("");
  const [results, setResults] = useState(null);
  const [open, setOpen] = useState(false);
  const containerRef = useRef(null);

  useEffect(() => {
    const trimmed = query.trim();
    if (trimmed.length < 2) {
      setResults(null);
      return;
    }
    const timer = setTimeout(() => {
      api
        .get("/api/search", { params: { q: trimmed } })
        .then((res) => setResults(res.data))
        .catch(() => setResults(null));
    }, 250);
    return () => clearTimeout(timer);
  }, [query]);

  useEffect(() => {
    function handleClickOutside(event) {
      if (containerRef.current && !containerRef.current.contains(event.target)) {
        setOpen(false);
      }
    }
    document.addEventListener("mousedown", handleClickOutside);
    return () => document.removeEventListener("mousedown", handleClickOutside);
  }, []);

  function goTo(path) {
    setQuery("");
    setResults(null);
    setOpen(false);
    navigate(path);
  }

  const hasResults = results && (results.topics.length > 0 || results.questions.length > 0);
  const showDropdown = open && query.trim().length >= 2;

  return (
    <div className="search-bar" ref={containerRef}>
      <svg className="search-icon" viewBox="0 0 20 20" fill="none" aria-hidden="true">
        <circle cx="9" cy="9" r="6.5" stroke="currentColor" strokeWidth="1.6" />
        <path d="M17 17L13.5 13.5" stroke="currentColor" strokeWidth="1.6" strokeLinecap="round" />
      </svg>
      <input
        type="text"
        value={query}
        placeholder={t("search.placeholder")}
        onChange={(e) => setQuery(e.target.value)}
        onFocus={() => setOpen(true)}
      />
      {showDropdown && (
        <div className="search-dropdown">
          {!hasResults && <div className="search-empty">{t("search.noResults")}</div>}
          {results?.topics.length > 0 && (
            <div className="search-group">
              <span className="search-group-title">{t("search.topics")}</span>
              {results.topics.map((topic) => (
                <button
                  key={`topic-${topic.id}`}
                  className="search-result"
                  onClick={() =>
                    goTo(topic.category === "istqb" ? `/istqb/${topic.slug}` : `/soft-skills/${topic.slug}`)
                  }
                >
                  {pick(topic, "title", lang)}
                </button>
              ))}
            </div>
          )}
          {results?.questions.length > 0 && (
            <div className="search-group">
              <span className="search-group-title">{t("search.questions")}</span>
              {results.questions.map((question) => (
                <button
                  key={`question-${question.id}`}
                  className="search-result"
                  onClick={() => goTo(`/interview-prep?q=${question.id}`)}
                >
                  {pick(question, "question", lang)}
                </button>
              ))}
            </div>
          )}
        </div>
      )}
    </div>
  );
}
