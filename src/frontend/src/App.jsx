import { useState } from "react";
import Chat from "./pages/Chat";
import AppRoutes from "./routers/Routes";
import languages from "../src/assets/jsons/languages.json";

const App = () => {
  const [nr, setNr] = useState(404);
  const [openAI, setOpenAI] = useState(false);
  const [lang, setLang] = useState("en");
  const language = languages[lang];
  return (
    <>
      <AppRoutes nr={nr} language={language} setLang={setLang} />
    </>
  );
};

export default App;
