import React, { useState, useRef, useEffect, useCallback } from 'react';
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
  useChatData,
  useChatInteract,
  useChatMessages,
  useConfig,
} from '@chainlit/react-client';

import { useSetRecoilState, useRecoilState } from 'recoil';
// import { toast } from 'sonner';
import { v4 as uuidv4 } from 'uuid';
import UploadButton from '../components/uploadButton';
import { atom } from 'recoil';
const ChatDataComponent = () => {
  const { loading, connected, error, elements, tasklists } = useChatData();
  console.log("elements", elements);
  // Use the data to render your component
  if (loading) return <p>Loading...</p>;
  if (error) return <p>Error connecting to chat...</p>;
  if (!connected) return <p>Disconnected...</p>;

  // Rest of your component logic
};
const attachmentsState = atom({
  key: 'AttachmentsState',
  default: []
});
function useUpload() {
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState(null);

  const uploadFile = async (file) => {
    setUploading(true);
    try {
      // Implement upload logic here
      // Example: await api.upload(file);
    } catch (err) {
      setError(err);
    } finally {
      setUploading(false);
    }
  };

  return { uploading, error, uploadFile };
}
const Chat = ({ language }) => {
  const [input, setInput] = useState("");
  const { sendMessage, replyMessage } = useChatInteract();
  const { messages } = useChatMessages();
  const messagesEndRef = useRef(null);
  const { config } = useConfig();
  const [attachments, setAttachments] = useRecoilState(attachmentsState);
  const { uploadFile } = useChatInteract();
  const uploadFileRef = useRef(uploadFile);

  useEffect(() => {
    if (messagesEndRef.current) {
      messagesEndRef.current.scrollIntoView({ behavior: "smooth" });
    }
  }, [messages]);

  useEffect(() => {
    uploadFileRef.current = uploadFile;
  }, [uploadFile]);

  const fileSpec = {
    max_size_mb: config?.features?.spontaneous_file_upload?.max_size_mb || 500,
    max_files: config?.features?.spontaneous_file_upload?.max_files || 20,
    accept: config?.features?.spontaneous_file_upload?.accept || ['*/*']
  };
  let attachements = [];
  const onFileUpload = useCallback(
    (payloads) => {
      console.log('Received payloads:', payloads);

      const filesArray = Array.isArray(payloads) ? payloads : [payloads];

      const newAttachments = filesArray.map((file) => {
        const id = uuidv4();
        console.log('Processing file:', file);

        if (typeof uploadFileRef.current !== 'function') {
          console.error('uploadFileRef.current is not a function:', uploadFileRef.current);
          return null;
        }

        const { xhr, promise } = uploadFileRef.current(file, (progress) => {
          setAttachments((prev) =>
            prev.map((attachment) => {
              if (attachment.id === id) {
                return { ...attachment, uploadProgress: progress };
              }
              return attachment;
            })
          );
        });

        promise
          .then((res) => {
            setAttachments((prev) =>
              prev.map((attachment) => {
                if (attachment.id === id) {
                  return {
                    ...attachment,
                    serverId: res.id,
                    uploaded: true,
                    uploadProgress: 100,
                    cancel: undefined
                  };
                }
                return attachment;
              })
            );
          })
          .catch((error) => {
            console.error(`Failed to upload ${file.name}: ${error.message}`);
            setAttachments((prev) => prev.filter((attachment) => attachment.id !== id));
          });

        return {
          id,
          type: file.type,
          name: file.name,
          size: file.size,
          uploadProgress: 0,
          cancel: () => {
            console.info(`Cancelled upload of ${file.name}`);
            xhr.abort();
            setAttachments((prev) => prev.filter((attachment) => attachment.id !== id));
          },
          remove: () => {
            setAttachments((prev) => prev.filter((attachment) => attachment.id !== id));
          }
        };
      });

      const validAttachments = newAttachments.filter(attachment => attachment !== null);
      setAttachments((prev) => [...prev, ...validAttachments]);
    },
    [uploadFileRef, setAttachments]
  );
  function onFileUploadError(error) {
    console.error('File upload error:', error);
    // Implement your error handling logic here
  }

  const upload = useUpload({
    spec: fileSpec,
    onResolved: onFileUpload,
    onError: onFileUploadError,
    options: { noClick: true }
  });
  const handleSend = () => {
    const content = input.trim();
    if (content) {
      const message = {
        name: "User",
        type: "user_message",
        output: content,
      };

      // Get the IDs of all uploaded files
      const uploadedFileIds = attachments
        .filter(attachment => attachment.uploaded && attachment.serverId)
        .map(attachment => ({ id: attachment.serverId }));

      sendMessage(message, uploadedFileIds);
      setInput("");
      setAttachments([]); // Clear attachments after sending
      handleReplyMessage();
    }
  };
  const handleFileUpload = useCallback((files) => {
    console.log('Files uploaded:', files);
    // Implement your file upload logic here
  }, []);

  const handleFileUploadError = useCallback((error) => {
    console.error('File upload error:', error);
    // Implement your error handling logic here
  }, []);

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
            {attachments.length > 0 && (
              <Box sx={{ mt: 1 }}>
                <Typography variant="caption">Uploaded files:</Typography>
                <List dense>
                  {attachments.map((attachment) => (
                    <ListItem key={attachment.id}>
                      <ListItemText primary={attachment.name} />
                    </ListItem>
                  ))}
                </List>
              </Box>
            )}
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
                      disabled={!config?.features?.spontaneous_file_upload?.enabled}
                      fileSpec={fileSpec}
                      onFileUpload={onFileUpload}
                      onFileUploadError={onFileUploadError}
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