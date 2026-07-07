import { useEffect, useRef, useState } from "react";
import { useTranslation } from "react-i18next";
import { getDailyTipCategory, setDailyTipCategory } from "../utils/settings";

const OPTIONS = ["mixed", "istqb", "soft_skills"];

export default function SettingsMenu() {
  const { t } = useTranslation();
  const [open, setOpen] = useState(false);
  const [category, setCategory] = useState(getDailyTipCategory());
  const containerRef = useRef(null);

  useEffect(() => {
    function handleClickOutside(event) {
      if (containerRef.current && !containerRef.current.contains(event.target)) {
        setOpen(false);
      }
    }
    document.addEventListener("mousedown", handleClickOutside);
    return () => document.removeEventListener("mousedown", handleClickOutside);
  }, []);

  function selectCategory(value) {
    setCategory(value);
    setDailyTipCategory(value);
  }

  return (
    <div className="settings-menu" ref={containerRef}>
      <button
        type="button"
        className="icon-btn"
        aria-label={t("settings.title")}
        onClick={() => setOpen((v) => !v)}
      >
        <svg viewBox="0 0 20 20" fill="none" aria-hidden="true">
          <circle cx="10" cy="10" r="2.6" stroke="currentColor" strokeWidth="1.5" />
          <path
            d="M10 2.8v1.6M10 15.6v1.6M17.2 10h-1.6M4.4 10H2.8M15.1 4.9l-1.1 1.1M6 14l-1.1 1.1M15.1 15.1L14 14M6 6 4.9 4.9"
            stroke="currentColor"
            strokeWidth="1.5"
            strokeLinecap="round"
          />
        </svg>
      </button>
      {open && (
        <div className="settings-panel">
          <span className="settings-panel-title">{t("settings.dailyTipCategory")}</span>
          {OPTIONS.map((option) => (
            <button
              key={option}
              className={option === category ? "settings-option active" : "settings-option"}
              onClick={() => selectCategory(option)}
            >
              {t(`settings.categories.${option}`)}
            </button>
          ))}
        </div>
      )}
    </div>
  );
}
