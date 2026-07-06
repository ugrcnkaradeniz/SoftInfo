import { useTranslation } from "react-i18next";
import { Route, Routes } from "react-router-dom";
import Navbar from "./components/Navbar";
import Home from "./pages/Home";
import InterviewPrep from "./pages/InterviewPrep";
import TopicDetail from "./pages/TopicDetail";
import TopicList from "./pages/TopicList";
import "./App.css";

function App() {
  const { t } = useTranslation();

  return (
    <div className="app-shell">
      <Navbar />
      <main>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route
            path="/istqb"
            element={
              <TopicList
                category="istqb"
                basePath="/istqb"
                title={t("nav.istqb")}
                subtitle={t("home.exploreIstqb")}
              />
            }
          />
          <Route path="/istqb/:slug" element={<TopicDetail backPath="/istqb" />} />
          <Route
            path="/soft-skills"
            element={
              <TopicList
                category="soft_skills"
                basePath="/soft-skills"
                title={t("nav.softSkills")}
                subtitle={t("home.exploreSoftSkills")}
              />
            }
          />
          <Route path="/soft-skills/:slug" element={<TopicDetail backPath="/soft-skills" />} />
          <Route path="/interview-prep" element={<InterviewPrep />} />
        </Routes>
      </main>
    </div>
  );
}

export default App;
