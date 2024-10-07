
import { useState } from 'react';
import Chat from './pages/Chat';
import AppRoutes from './routers/Routes';

const App = () => {
  const [nr, setNr] = useState(404);
  const [openAI, setOpenAI] = useState(true);
  return (
    <>
      <div
        className='app'
        style={
          openAI ?
          {width: "75%"}
          :
          {width: "100%"}
        }
      >
        <AppRoutes
          nr={nr}
        />
      </div>
      <div
        className='chat'
        style={
          openAI ?
          {width: "25%"}
          :
          {width: "0%"}
        }
      >
        <Chat
          nr={nr}
          setNr={setNr}
        />
      </div>
    </>
  )
}

export default App;
