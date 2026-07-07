import i18n from "i18next";
import LanguageDetector from "i18next-browser-languagedetector";
import { initReactI18next } from "react-i18next";

const resources = {
  tr: {
    translation: {
      appName: "SoftInfo",
      nav: {
        home: "Ana Sayfa",
        istqb: "ISTQB",
        softSkills: "Soft Skills",
        interview: "Mülakat Atölyesi",
      },
      home: {
        heroTitle: "Test Sektörü için Öğrenme Alanın",
        heroSubtitle:
          "ISTQB temelleri, soft skills ve teknik mülakat hazırlığı — gerçek iş deneyimlerinden örneklerle.",
        dailyTipTitle: "Günün Konusu",
        exploreIstqb: "ISTQB Konularını Keşfet",
        exploreSoftSkills: "Soft Skills Konularını Keşfet",
        categories: {
          istqb: "ISTQB Temelleri",
          softSkills: "Soft Skills",
          interview: "Mülakat Atölyesi",
          interviewSub: "Java, Selenium, Cypress",
        },
        progressLabel: "Öğrendiğin Kartlar: {{learned}}/{{total}}",
      },
      common: {
        loading: "Yükleniyor...",
        error: "Bir şeyler ters gitti.",
        readMore: "Devamını Oku",
        back: "Geri",
        realWorldExample: "Gerçek İş Deneyiminden Örnek",
      },
      interview: {
        title: "Mülakat Atölyesi",
        subtitle: "Test/QA pozisyonları için sık sorulan sorular ve örnek cevaplar.",
        all: "Tümü",
        junior: "Junior",
        mid: "Mid",
        senior: "Senior",
        answer: "Cevap",
      },
      search: {
        placeholder: "Ara... (örn. SDLC)",
        noResults: "Sonuç bulunamadı.",
        topics: "Konular",
        questions: "Mülakat Soruları",
      },
      settings: {
        title: "Ayarlar",
        dailyTipCategory: "Günün Konusu Tercihi",
        categories: {
          mixed: "Karışık",
          istqb: "ISTQB",
          soft_skills: "Soft Skills",
        },
      },
      progress: {
        markLearned: "Öğrendim",
        learned: "Öğrendin",
      },
      flashcards: {
        studyButton: "Kartlarla Çalış",
        theory: "Teorik Bilgi",
        repeat: "Tekrar Et",
        done: "Bu kategorideki tüm kartları tamamladın!",
      },
    },
  },
  en: {
    translation: {
      appName: "SoftInfo",
      nav: {
        home: "Home",
        istqb: "ISTQB",
        softSkills: "Soft Skills",
        interview: "Interview Workshop",
      },
      home: {
        heroTitle: "Your Learning Space for the Testing Industry",
        heroSubtitle:
          "ISTQB fundamentals, soft skills and technical interview prep — with real work-experience examples.",
        dailyTipTitle: "Today's Topic",
        exploreIstqb: "Explore ISTQB Topics",
        exploreSoftSkills: "Explore Soft Skills Topics",
        categories: {
          istqb: "ISTQB Fundamentals",
          softSkills: "Soft Skills",
          interview: "Interview Workshop",
          interviewSub: "Java, Selenium, Cypress",
        },
        progressLabel: "Cards Learned: {{learned}}/{{total}}",
      },
      common: {
        loading: "Loading...",
        error: "Something went wrong.",
        readMore: "Read More",
        back: "Back",
        realWorldExample: "Real-World Experience Example",
      },
      interview: {
        title: "Interview Workshop",
        subtitle: "Commonly asked questions and sample answers for Test/QA roles.",
        all: "All",
        junior: "Junior",
        mid: "Mid",
        senior: "Senior",
        answer: "Answer",
      },
      search: {
        placeholder: "Search... (e.g. SDLC)",
        noResults: "No results found.",
        topics: "Topics",
        questions: "Interview Questions",
      },
      settings: {
        title: "Settings",
        dailyTipCategory: "Daily Topic Preference",
        categories: {
          mixed: "Mixed",
          istqb: "ISTQB",
          soft_skills: "Soft Skills",
        },
      },
      progress: {
        markLearned: "Mark as Learned",
        learned: "Learned",
      },
      flashcards: {
        studyButton: "Study with Flashcards",
        theory: "Theoretical Info",
        repeat: "Repeat",
        done: "You've completed all cards in this category!",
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
