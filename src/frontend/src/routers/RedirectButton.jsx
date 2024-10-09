import {
  Box,
  Button,
} from "@mui/material";
import { Link } from "react-router-dom";

function RedirectButton({to, text}) {
  return (
    <Box>
      <Link to={to}>
        <Button
          variant="contained"
          color="primary"
          sx={{ textTransform: "none", mr: 1 }}
        >
          {text}
        </Button>
      </Link>
    </Box>
  )
}

export default RedirectButton