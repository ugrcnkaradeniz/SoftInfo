import { useTranslation } from "react-i18next";
import { NavLink } from "react-router-dom";

export default function Navbar() {
  const { t, i18n } = useTranslation();

  const linkClass = ({ isActive }) => (isActive ? "nav-link active" : "nav-link");

  return (
    <header className="navbar">
      <div className="navbar-inner">
        <NavLink to="/" className="brand">
          {t("appName")}
        </NavLink>
        <nav className="nav-links">
          <NavLink to="/" end className={linkClass}>
            {t("nav.home")}
          </NavLink>
          <NavLink to="/istqb" className={linkClass}>
            {t("nav.istqb")}
          </NavLink>
          <NavLink to="/soft-skills" className={linkClass}>
            {t("nav.softSkills")}
          </NavLink>
          <NavLink to="/interview-prep" className={linkClass}>
            {t("nav.interview")}
          </NavLink>
        </nav>
        <div className="lang-switch">
          <button
            className={i18n.language.startsWith("tr") ? "active" : ""}
            onClick={() => i18n.changeLanguage("tr")}
          >
            TR
          </button>
          <button
            className={i18n.language.startsWith("en") ? "active" : ""}
            onClick={() => i18n.changeLanguage("en")}
          >
            EN
          </button>
        </div>
      </div>
    </header>
  );
}
