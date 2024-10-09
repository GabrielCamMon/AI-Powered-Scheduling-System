// import { Input } from "@/components/ui/input";
// import { Button } from "@/components/ui/button";
// import { v4 } from "uuid";
import { Input, Button } from '@mui/material';

import {
  ChainlitContext,
  accessTokenState,
  messagesState,
  updateMessageById,
  useChatData,
  useChatInteract,
  useChatMessages
} from '@chainlit/react-client';

import { useState } from "react";
import { useRecoilValue } from "recoil";

const ChatDataComponent = () => {
  const { loading, connected, error, actions, elements } = useChatData();
  console.log("actions", actions)
  console.log("elements", elements)
  // Use the data to render your component
  if (loading) return <p>Loading...</p>;
  if (error) return <p>Error connecting to chat...</p>;
  if (!connected) return <p>Disconnected...</p>;

  // Rest of your component logic
};
export default function Chat() {

  const [inputValue, setInputValue] = useState("");
  const { sendMessage, replyMessage } = useChatInteract();
  const { messages } = useChatMessages();
  console.log("messages", messages)
  const handleSendMessage = () => {
    const content = inputValue.trim();
    if (content) {
      const message = {
        name: "User",
        type: "user_message",
        output: content,
      };
      sendMessage(message, []);
      setInputValue("");
      handleReplyMessage()
    }
  };
  const handleReplyMessage = () => {
    const message = {
      output: 'Replying to your message', type: "user_message",
    };
    replyMessage(message);
  };
  const renderMessage = (message) => {
    const dateOptions = {
      hour: "2-digit",
      minute: "2-digit",
    };
    const date = new Date(message.createdAt).toLocaleTimeString(
      undefined,
      dateOptions
    );
    if (message.output === "") { return null }
    return (
      <div key={message.id} className="flex items-start space-x-2">
        <div className="w-20 text-sm text-green-500">{message.name}</div>
        <div className="flex-1 border rounded-lg p-2">
          <p className="text-black dark:text-white">
            {message.output ? message.output : "No message"}
          </p>
          <small className="text-xs text-gray-500">{date}</small>
        </div>
      </div>
    );
  };
  return (
    <div className="min-h-screen bg-gray-100 dark:bg-gray-900 flex flex-col">
      <div className="flex-1 overflow-auto p-6">
        <div className="space-y-4">
          {messages.map((message) => renderMessage(message))}
        </div>
      </div>
      <div className="border-t p-4 bg-white dark:bg-gray-800">
        <ChatDataComponent />

        <div className="flex items-center space-x-2">
          <Input
            autoFocus
            className="flex-1"
            id="message-input"
            placeholder="Type a message"
            value={inputValue}
            onChange={(e) => setInputValue(e.target.value)}
            onKeyUp={(e) => {
              if (e.key === "Enter") {
                handleSendMessage();
              }
            }}
          />
          <Button onClick={handleSendMessage} type="submit">
            Send
          </Button>
        </div>
      </div>
    </div>
  );
}