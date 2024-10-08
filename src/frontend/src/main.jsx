import "./index.css";
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import App from "./App.jsx";
import { ThemeProvider } from "@mui/material";

import { createTheme } from "@mui/material/styles";

// import { GoogleOAuthProvider } from "@react-oauth/google"

const theme = createTheme({
  typography: {
    fontFamily: "Inter, Arial, sans-serif",
  },
  palette: {
    primary: {
      main: "#F594B4",
    },
    secondary: {
      main: "#f50057",
    },
  },
});

export default theme;

createRoot(document.getElementById("root")).render(
  <StrictMode>
    <ThemeProvider theme={theme}>
      <App />
    </ThemeProvider>
  </StrictMode>
);

// createRoot(document.getElementById("root")).render(
//   <StrictMode>
//     <GoogleOAuthProvider
//       clientId={import.meta.env.VITE_REACT_APP_GOOGLE_CLIENT_ID}
//     >
//       <ThemeProvider theme={theme}>
//         <App />
//       </ThemeProvider>
//     </GoogleOAuthProvider>
//   </StrictMode>
// );
