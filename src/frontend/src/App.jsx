import React, { useState } from 'react';
import Chat from "./pages/Chat";
import AppRoutes from "./routers/Routes";
import languages from "../src/assets/jsons/languages.json";
import { RecoilRoot } from 'recoil';
import { ChainlitAPI, ChainlitContext } from '@chainlit/react-client';
const CHAINLIT_SERVER_URL = 'http://localhost:8000/chainlit-tool';
const apiClient = new ChainlitAPI(CHAINLIT_SERVER_URL, 'chainlit_tools_app');
const App = () => {
  const [lang, setLang] = useState("en");
  const language = languages[lang];
  return (
    <>
      <React.StrictMode>
        <ChainlitContext.Provider value={apiClient}>
          <RecoilRoot>
            <AppRoutes language={language} setLang={setLang} />
          </RecoilRoot>
        </ChainlitContext.Provider>
      </React.StrictMode>
    </>
  );
};

export default App;
