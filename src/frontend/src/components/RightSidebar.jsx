import React from "react";
import { styled } from "@mui/material/styles";
import { Box, IconButton, Drawer } from "@mui/material";

import ChevronRightIcon from "@mui/icons-material/ChevronRight";

import ModeCommentIcon from "@mui/icons-material/ModeComment";

const drawerWidth = 400;

const MainRight = styled("main", {
  shouldForwardProp: (prop) => prop !== "open",
})(({ theme, open }) => ({
  flexGrow: 1,
  transition: theme.transitions.create("margin", {
    easing: theme.transitions.easing.sharp,
    duration: theme.transitions.duration.leavingScreen,
  }),
  marginRight: open ? 0 : `-${drawerWidth}px`,
}));

const DrawerHeaderRight = styled("div")(({ theme }) => ({
  display: "flex",
  alignItems: "center",
  padding: theme.spacing(0, 1),
  ...theme.mixins.toolbar,
  justifyContent: "flex-start", // Alinha o ícone de fechar à esquerda
}));

export default function SidebarLayoutRight({ children }) {
  const [open, setOpen] = React.useState(false);

  const handleDrawerOpen = () => {
    setOpen(true);
  };

  const handleDrawerClose = () => {
    setOpen(false);
  };

  return (
    <Box sx={{ display: "flex" }}>
      <MainRight open={open}>
        <DrawerHeaderRight />
      </MainRight>
      {!open && (
        <IconButton
          color="inherit"
          aria-label="open drawer"
          onClick={handleDrawerOpen}
          edge="end"
          sx={{
            position: "fixed",
            right: 16,
            top: 10,
            zIndex: 2000, // Aumenta o zIndex para ficar na frente
          }}
          id="open-chat-button"
        >
          <ModeCommentIcon />
        </IconButton>
      )}
      <Drawer
        sx={{
          width: drawerWidth,
          flexShrink: 0,
          "& .MuiDrawer-paper": {
            width: drawerWidth,
            boxSizing: "border-box",
          },
        }}
        variant="persistent"
        anchor="right"
        open={open}
      >
        <DrawerHeaderRight>
          <IconButton onClick={handleDrawerClose}>
            <ChevronRightIcon />
          </IconButton>
        </DrawerHeaderRight>

        <Box sx={{ color: "white", padding: 2 }}></Box>
        <Box>{children}</Box>
      </Drawer>
    </Box>
  );
}
