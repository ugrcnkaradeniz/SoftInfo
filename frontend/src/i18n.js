import i18n from "i18next";
import LanguageDetector from "i18next-browser-languagedetector";
import { initReactI18next } from "react-i18next";

const resources = {
  tr: {
    translation: {
      appName: "SkillHub",
      nav: {
        home: "Ana Sayfa",
        istqb: "ISTQB",
        softSkills: "Soft Skills",
        interview: "Mülakat Hazırlık",
      },
      home: {
        heroTitle: "Test Sektörü için Öğrenme Alanın",
        heroSubtitle:
          "ISTQB temelleri, soft skills ve teknik mülakat hazırlığı — gerçek iş deneyimlerinden örneklerle.",
        dailyTipTitle: "Günün Konusu",
        exploreIstqb: "ISTQB Konularını Keşfet",
        exploreSoftSkills: "Soft Skills Konularını Keşfet",
        exploreInterview: "Mülakat Sorularına Bak",
      },
      common: {
        loading: "Yükleniyor...",
        error: "Bir şeyler ters gitti.",
        readMore: "Devamını Oku",
        back: "Geri",
        realWorldExample: "Gerçek İş Deneyiminden Örnek",
      },
      interview: {
        title: "Teknik Mülakat Hazırlığı",
        subtitle: "Test/QA pozisyonları için sık sorulan sorular ve örnek cevaplar.",
        all: "Tümü",
        junior: "Junior",
        mid: "Mid",
        senior: "Senior",
        answer: "Cevap",
      },
    },
  },
  en: {
    translation: {
      appName: "SkillHub",
      nav: {
        home: "Home",
        istqb: "ISTQB",
        softSkills: "Soft Skills",
        interview: "Interview Prep",
      },
      home: {
        heroTitle: "Your Learning Space for the Testing Industry",
        heroSubtitle:
          "ISTQB fundamentals, soft skills and technical interview prep — with real work-experience examples.",
        dailyTipTitle: "Today's Topic",
        exploreIstqb: "Explore ISTQB Topics",
        exploreSoftSkills: "Explore Soft Skills Topics",
        exploreInterview: "Browse Interview Questions",
      },
      common: {
        loading: "Loading...",
        error: "Something went wrong.",
        readMore: "Read More",
        back: "Back",
        realWorldExample: "Real-World Experience Example",
      },
      interview: {
        title: "Technical Interview Prep",
        subtitle: "Commonly asked questions and sample answers for Test/QA roles.",
        all: "All",
        junior: "Junior",
        mid: "Mid",
        senior: "Senior",
        answer: "Answer",
      },
    },
  },
};

i18n
  .use(LanguageDetector)
  .use(initReactI18next)
  .init({
    resources,
    fallbackLng: "tr",
    interpolation: { escapeValue: false },
  });

export default i18n;
