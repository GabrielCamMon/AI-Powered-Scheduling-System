import React, { useState, useRef, useEffect } from 'react';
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
import {
  ChainlitContext,
  accessTokenState,
  messagesState,
  updateMessageById,
  useChatData,
  useChatInteract,
  useChatMessages
} from '@chainlit/react-client';
import UploadButton from '../components/uploadButton';

const handleFileUpload = (payloads) => {
  console.log('File uploaded:', payloads);
  // Handle the uploaded file(s) here
};

const handleFileUploadError = (error) => {
  console.error('File upload error:', error);
  // Handle the upload error here
};

const fileSpec = {
  // Define your file upload specifications here
  // For example:
  // accept: 'image/*,.pdf',
  // maxSize: 5 * 1024 * 1024, // 5MB
};

const ChatDataComponent = () => {
  const { loading, connected, error, actions, elements } = useChatData();
  console.log("actions", actions);
  console.log("elements", elements);

  if (loading) return <p>Loading...</p>;
  if (error) return <p>Error connecting to chat...</p>;
  if (!connected) return <p>Disconnected...</p>;

  return null; // or render something based on actions and elements
};

const Chat = ({ language }) => {
  const [input, setInput] = useState("");
  const { sendMessage, replyMessage } = useChatInteract();
  const { messages } = useChatMessages();
  console.log("messages", messages)
  const messagesEndRef = useRef(null);

  useEffect(() => {
    if (messagesEndRef.current) {
      messagesEndRef.current.scrollIntoView({ behavior: "smooth" });
    }
  }, [messages]);

  const handleSend = () => {
    const content = input.trim();
    if (content) {
      const message = {
        name: "User",
        type: "user_message",
        output: content,
      };
      sendMessage(message, []);
      setInput("");
      handleReplyMessage();
    }
  };

  const handleReplyMessage = () => {
    const message = {
      output: 'Replying to your message',
      type: "user_message",
    };
    replyMessage(message);
  };

  const renderMessage = (message) => {
    // if (message.output === "") return null;

    const dateOptions = {
      hour: "2-digit",
      minute: "2-digit",
    };
    const date = new Date(message.createdAt).toLocaleTimeString(
      undefined,
      dateOptions
    );

    return (
      <ListItem
        key={message.id}
        sx={{
          display: "flex",
          flexDirection: message.type === "user_message" ? "row-reverse" : "row",
          alignItems: "center",
          mb: 1,
        }}
      >
        <Box
          sx={{
            backgroundColor: message.type === "user_message" ? "#d0d0d0" : "#006C68",
            borderRadius: "10px",
            color: message.type === "user_message" ? "black" : "white",
            padding: "8px 12px",
            maxWidth: "45%",
            position: "relative",
            wordWrap: "break-word",
          }}
        >
          <ListItemText primary={message.output} />
          <Box
            sx={{
              position: "absolute",
              bottom: "-8px",
              left: message.type === "user_message" ? "auto" : "10px",
              right: message.type === "user_message" ? "10px" : "auto",
              width: 0,
              height: 0,
              borderLeft: "8px solid transparent",
              borderRight: "8px solid transparent",
              borderTop: message.type === "user_message" ? "8px solid #d0d0d0" : "8px solid #006C68",
              borderBottom: "none",
            }}
          />
        </Box>
      </ListItem>
    );
  };

  return (
    <Container
      maxWidth="md"
      sx={{
        height: "100vh",
        display: "flex",
        flexDirection: "column",
      }}
    >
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
            {language.chat} Chat
          </Typography>
          <List>
            {messages.map((msg) => renderMessage(msg))}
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
            <TextField
              variant="outlined"
              size="small"
              fullWidth
              value={input}
              onChange={(e) => setInput(e.target.value)}
              onKeyDown={(e) => e.key === "Enter" && handleSend()}
              placeholder={language.message_ai}
              sx={{
                backgroundColor: "#f0f0f0",
                fontSize: "16px",
                borderRadius: "20px",
                "& fieldset": {
                  border: "none",
                },
              }}
              InputProps={{
                endAdornment: (
                  <InputAdornment position="end">
                    <UploadButton
                      disabled={false}
                      fileSpec={fileSpec}
                      onFileUpload={handleFileUpload}
                      onFileUploadError={handleFileUploadError}
                    />
                    <IconButton onClick={handleSend}>
                      <ArrowForwardIcon sx={{ color: "black", fontSize: "16px" }} />
                    </IconButton>
                  </InputAdornment>
                ),
              }}
            />
          </Box>
        </Box>
      </Box>
    </Container>
  );
};

export default Chat;