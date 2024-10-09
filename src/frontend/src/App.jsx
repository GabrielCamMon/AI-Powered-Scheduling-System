import React, { useState } from 'react';
import { RecoilRoot } from 'recoil';
import { ChainlitAPI, ChainlitContext } from '@chainlit/react-client';
import Chat from './pages/Chat';
import AppRoutes from './routers/Routes';
import languages from "../src/assets/jsons/languages.json";

import { useEffect } from 'react';

const useChainlitWebSocket = () => {
  useEffect(() => {
    const ws = new WebSocket('ws://localhost:8000/chainlit-tool');
    let closeTimeout;

    ws.onopen = () => {
      console.log('Connected to Chainlit WebSocket');
      closeTimeout = setTimeout(() => {
        ws.close();
      }, 60000); // 60000 milliseconds = 1 minute
    };

    ws.onmessage = (event) => {
      const message = JSON.parse(event.data);
      console.log('Received message from Chainlit:', message);
    };

    ws.onerror = (error) => {
      console.error('Chainlit WebSocket error:', error);
    };

    ws.onclose = () => {
      console.log('Chainlit WebSocket connection closed');
    };

    return () => {
      clearTimeout(closeTimeout);
      ws.close();
    };
  }, []);
};

const CHAINLIT_SERVER_URL = 'http://localhost:8000/chainlit-tool';
const apiClient = new ChainlitAPI(CHAINLIT_SERVER_URL, 'chainlit_tools_app');
// Initialize the WebSocket connection
const ws = new WebSocket('ws://localhost:8000/chainlit-tool');

// Event listener for connection open
ws.onopen = () => {
  console.log('Connected to the WebSocket server');
};

// Event listener for receiving messages
ws.onmessage = (event) => {
  const message = JSON.parse(event.data);
  console.log('Received message:', message);
};

// Event listener for connection errors
ws.onerror = (error) => {
  console.log('WebSocket error:', error);
};

// Event listener for connection close
ws.onclose = () => {
  console.log('WebSocket connection closed');
};

const AppContent = () => {
  const [nr, setNr] = useState(404);
  const [openAI, setOpenAI] = useState(false);
  const [lang, setLang] = useState("en");
  const language = languages[lang];

  return (
    <>
      <div className='nav centered'>
        Nav
      </div>
      <div
        className='app'
        style={openAI ? { width: "65%" } : { width: "88%" }}
      >
        <AppRoutes
          nr={nr}
          language={language}
          setLang={setLang}
        />
      </div>
      <div
        className='chat'
        style={openAI ? { width: "25%" } : { width: "2%" }}
      >
        {openAI ? (
          <Chat
            nr={nr}
            setNr={setNr}
            setOpenAI={setOpenAI}
            language={language}
            setLang={setLang}
          />
        ) : (
          <div
            className='open-ai'
            onClick={() => setOpenAI(true)}
          ></div>
        )}
      </div>
    </>
  );
};

const App = () => {
  return (
    <React.StrictMode>
      <ChainlitContext.Provider value={apiClient}>
        <RecoilRoot>
          <AppContent />
        </RecoilRoot>
      </ChainlitContext.Provider>
    </React.StrictMode>
  );
};

export default App;