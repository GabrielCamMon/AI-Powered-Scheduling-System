import RightSidebar from "./RightSidebar";
import Chat from "./Chat";

const ChatRouter = ({ children }, language, setLang) => (
  <div>
    {children}
    <RightSidebar>
      <Chat language={language} setLang={setLang} />
    </RightSidebar>
  </div>
);

export default ChatRouter;
