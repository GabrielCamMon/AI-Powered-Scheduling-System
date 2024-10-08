
import { useState } from 'react';
import Chat from './pages/Chat';
import AppRoutes from './routers/Routes';
import languages from "../src/assets/jsons/languages.json"

const App = () => {
  const [nr, setNr] = useState(404);
  const [openAI, setOpenAI] = useState(false);
  const [lang, setLang] = useState("en");
  const language = languages[lang];
  return (
    <>
      <div
        className='nav centered'
      >
        Nav
      </div>
      <div
        className='app'
        style={
          openAI ?
          {width: "65%"}
          :
          {width: "88%"}
        }
      >
        <AppRoutes
          nr={nr}
          language={language}
          setLang={setLang}
        />
      </div>
      <div
        className='chat'
        style={
          openAI ?
          {width: "25%"}
          :
          {width: "2%"}
        }
      >
        {
          openAI ?
          <Chat
            nr={nr}
            setNr={setNr}
            setOpenAI={setOpenAI}
            language={language}
            setLang={setLang}
          />
          :
          <div
            className='open-ai'
            onClick={() => {
              setOpenAI(true)
            }}
          ></div>
        }
      </div>
    </>
  )
}

export default App;
