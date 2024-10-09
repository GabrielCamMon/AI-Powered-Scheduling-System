import {
  Box,
  TextField,
  IconButton,
  Divider,
  Typography,
  List,
  ListItem,
  ListItemText,
  InputAdornment,
  Container,
} from "@mui/material";
import ArrowForwardIcon from "@mui/icons-material/ArrowForward";
import { useState, useRef, useEffect } from "react";
import { useChatSession } from '@chainlit/react-client';
import { useChatMessages } from '@chainlit/react-client';
import { useChatInteract } from '@chainlit/react-client';
import { useChatData } from '@chainlit/react-client';



const Chat = ({ nr, setNr, setOpenAI, language, setLang }) => {
  const { connect, disconnect, chatProfile, setChatProfile } = useChatSession();
  const { testMessages, firstUserMessage } = useChatMessages();
  console.log("testMessages", testMessages)
  console.log("firstUserMessage", firstUserMessage)
  // Connect to the WebSocket server
  useEffect(() => {
    connect({
      userEnv: {
        /* user environment variables */
      },
    });

    return () => {
      // disconnect();
    };
  }, []);
  const ChatDataComponent = () => {
    const {
      actions,
      askUser,
      avatars,
      chatSettingsDefaultValue,
      chatSettingsInputs,
      chatSettingsValue,
      connected,
      disabled,
      elements,
      error,
      loading,
      tasklists
    } = useChatData();

    if (loading) return <p>Loading...</p>;
    if (error) return <p>Error connecting to chat...</p>;
    if (!connected) return <p>Disconnected...</p>;
    if (connected) {
      console.log("Chat Data:", {
        actions,
        askUser,
        avatars,
        chatSettingsDefaultValue,
        chatSettingsInputs,
        chatSettingsValue,
        connected,
        disabled,
        elements,
        tasklists
      });
      return <p>Connected to chat successfully!</p>;
    }
  };

  const { sendMessage, replyMessage } = useChatInteract();
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const messagesEndRef = useRef(null);

  const handleSend = () => {
    if (input.trim()) {
      // Simulate a response after sending a message
      // const newMessages = [...messages, { text: input, type: "sent" }];


      // Simulate a response from the bot

    }
  };
  const handleSendMessage = () => {
    const message = { output: input, id: crypto.randomUUID() };
    let test = sendMessage(message);
    console.log("replyMessage")
    console.log(message)
    console.log(test)
    setInput("");
    setMessages([...messages, message]);
  };

  const handleReplyMessage = async () => {
    try {
      const message = { output: 'Replying to your message', id: crypto.randomUUID() };

      // Call replyMessage and wait for it to complete
      replyMessage(message);

      // Log the response from replyMessage
      console.log("Reply Message Response:", replyResponse);

      // Update the messages state with the new message
      setMessages((prevMessages) => [...prevMessages, message]);
    } catch (error) {
      console.error("Error replying to message:", error);
    }
  };

  const handleOurButton = () => {
    console.log(input)
    setNr(nr + 1)
  }

  // useEffect(() => {
  //   if (messagesEndRef.current) {
  //     messagesEndRef.current.scrollIntoView({ behavior: "smooth" });
  //   }
  // }, [messages]);



  return (
    <div
      className="chat-module"
    >
      <div>
        {messages.map((message) => (
          <p key={message.id}>{message.content}</p>
        ))}
      </div>
      <Container
        maxWidth="md"
        sx={{
          height: "50vh",
          display: "flex",
          flexDirection: "column",
        }}
      >
        <div>
          {messages.map((message) => (
            <p key={message.id}>{message.content}</p>
          ))}
        </div>

        <Box
          sx={{
            gap: 1,
            p: 1,
            top: 0,
            zIndex: 1,
            position: "sticky",
            backgroundColor: "white",
          }}
        >
          <Divider />
        </Box>

        <Box
          sx={{
            flex: 1,
            display: "flex",
            flexDirection: "column",
          }}
        >
          <Box
            sx={{
              flex: 1,
              display: "flex",
              flexDirection: "column",
              p: 2,
            }}
          >
            <Typography variant="h5" gutterBottom sx={{ fontWeight: "bold" }}>
              {language.chat}
            </Typography>
            <List>
              {messages.map((msg, index) => (
                <ListItem
                  key={index}
                  sx={{
                    display: "flex",
                    flexDirection: msg.type === "sent" ? "row-reverse" : "row",
                    alignItems: "center",
                    mb: 1,
                  }}
                >
                  <Box
                    sx={{
                      backgroundColor:
                        msg.type === "sent" ? "#d0d0d0" : "#006C68", // Cinza para enviado e verde para recebido
                      borderRadius: "10px",
                      color: msg.type === "sent" ? "black" : "white",
                      padding: "8px 12px",
                      maxWidth: "45%",
                      position: "relative",
                      wordWrap: "break-word",
                    }}
                  >
                    <ListItemText primary={msg.text} />
                    <Box
                      sx={{
                        position: "absolute",
                        bottom: "-8px",
                        left: msg.type === "sent" ? "auto" : "10px",
                        right: msg.type === "sent" ? "10px" : "auto",
                        width: 0,
                        height: 0,
                        borderLeft: "8px solid transparent",
                        borderRight: "8px solid transparent",
                        borderTop:
                          msg.type === "sent"
                            ? "8px solid #d0d0d0"
                            : "8px solid #006C68",
                        borderBottom: "none",
                      }}
                    />
                  </Box>
                </ListItem>
              ))}
              <div ref={messagesEndRef} />
            </List>
          </Box>

          <Box
            sx={{
              gap: 1,
              p: 1,
              bottom: 0,
              zIndex: 1,
              position: "sticky",
              backgroundColor: "white",
            }}
          >
            <Divider />
            <ChatDataComponent />
            <Box
              sx={{
                marginTop: 4,
                display: "flex",
                alignItems: "center",
              }}
            >
              <button onClick={handleReplyMessage}>Reply to Message</button>

              <TextField
                variant="outlined"
                size="small"
                fullWidth
                value={input}
                onChange={(e) => setInput(e.target.value)}
                onKeyDown={(e) => e.key === "Enter" && handleSendMessage()}
                placeholder={language.message_ai}
                sx={{
                  backgroundColor: "#f0f0f0",
                  fontSize: "16px",
                  borderRadius: "20px",
                  "& fieldset": {
                    border: "none",
                  },
                }}
                slotProps={{
                  input: {
                    endAdornment: (
                      <InputAdornment position="end">
                        <IconButton onClick={handleSend}>
                          <ArrowForwardIcon
                            sx={{ color: "black", fontSize: "16px" }}
                          />
                        </IconButton>
                      </InputAdornment>
                    ),
                  },
                }}
              />
            </Box>
          </Box>
        </Box>
      </Container>
      <div
        className="close-ai centered"
        onClick={() => {
          setOpenAI(false)
        }}
      >
        Esc
      </div>
    </div>
  );
};

export default Chat;
