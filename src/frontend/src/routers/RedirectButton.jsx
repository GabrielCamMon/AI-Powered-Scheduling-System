import {
  Box,
  Button,
} from "@mui/material";
import { Link } from "react-router-dom";
import { openAIChat } from "../utills/utils";
import { useChatInteract } from '@chainlit/react-client';
import { useEffect } from "react";

function RedirectButton({to, text}) {
  const { sendMessage, replyMessage } = useChatInteract();

  // Handling redirection and messaging on button click
  const handleClick = () => {
    if (to === "/employees/addemployees") {
      const message = {
        name: "User",
        type: "user_message",
        output: "I would like to add an employee.",
      };
      sendMessage(message, []);
      openAIChat(); // Call your chat function
    }
  }

  return (
    <Box>
      {to === "/employees/addemployees" ? (
        <Button
          variant="contained"
          color="primary"
          sx={{ textTransform: "none", mr: 1 }}
          onClick={handleClick} // Call onClick handler when clicked
        >
          {text}
        </Button>
      ) : (
        <Link to={to}>
          <Button
            variant="contained"
            color="primary"
            sx={{ textTransform: "none", mr: 1 }}
          >
            {text}
          </Button>
        </Link>
      )}
    </Box>
  );
}

export default RedirectButton;
