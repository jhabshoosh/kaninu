import { useTranslation } from "react-i18next";
import "./App.css";

function App() {
  const { t, i18n } = useTranslation();

  const isRtl = i18n.language === "he";

  const toggleLanguage = () => {
    i18n.changeLanguage(isRtl ? "en" : "he");
  };

  return (
    <div dir={isRtl ? "rtl" : "ltr"}>
      <header className="header">
        <h1>{t("app.title")}</h1>
        <p>{t("app.subtitle")}</p>
        <button className="lang-toggle" onClick={toggleLanguage}>
          {t("common.language")}
        </button>
      </header>
      <main className="main">
        <textarea
          className="grocery-input"
          placeholder={t("grocery.placeholder")}
          rows={8}
        />
        <button className="compare-btn">{t("grocery.compare")}</button>
      </main>
    </div>
  );
}

export default App;
