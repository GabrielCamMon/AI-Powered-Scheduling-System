import RightSidebar from "../components/RightSidebar";
import Chat from "../pages/Chat";

const ChatRouter = ({ children }, language, setLang) => (
  <div>
    {children}
    <RightSidebar>
      <Chat language={language} setLang={setLang} />
    </RightSidebar>
  </div>
);

export default ChatRouter;
