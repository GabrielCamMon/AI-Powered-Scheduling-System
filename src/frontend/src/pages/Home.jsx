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

/*
import { GoogleLogin } from "@react-oauth/google";
import * as JWT_Decode from "jwt-decode";
import { useGoogleLogin } from "@react-oauth/google";
*/


const Chat = ({language, setLanguage}) => {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const messagesEndRef = useRef(null);

  const handleSend = () => {
    if (input.trim()) {
      // Simulate a response after sending a message
      const newMessages = [...messages, { text: input, type: "sent" }];
      setMessages(newMessages);
      setInput("");

      // Simulate a response from the bot
      setTimeout(() => {
        setMessages([...newMessages, { text: "Resposta", type: "received" }]);
      }, 500); // Adjust the delay as needed
    }
  };

  useEffect(() => {
    if (messagesEndRef.current) {
      messagesEndRef.current.scrollIntoView({ behavior: "smooth" });
    }
  }, [messages]);

  /*
  const login = useGoogleLogin({
    onSuccess: (tokenResponse) => console.log(tokenResponse)
  });
  */

  return (
    <Container
      maxWidth="md"
      sx={{
        height: "100vh",
        display: "flex",
        flexDirection: "column",
      }}
    >
      {/* 
        <GoogleLogin 
          onSuccess={(credentialResponse) => {
            let credentialResponseDecoded = JWT_Decode.jwtDecode(credentialResponse.credential);
            console.log(credentialResponseDecoded);
          }}
          onError={() => {
            console.log("Login failed mannen");
          }}
        />
          
        <div
          onClick={() => login()}
        >
          {language.log_in}
        </div>
       */}
      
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
            Skip this page for now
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
  );
};

export default Chat;
