import {
  Typography,
  IconButton,
} from "@mui/material";
import ArrowUpwardIcon from "@mui/icons-material/ArrowUpward";
import ArrowDownwardIcon from "@mui/icons-material/ArrowDownward";

function SortingBtn({language, sortAsc, setSortAsc}) {
  const handleSortClick = () => {
    setSortAsc((prev) => !prev);
  };
  return (
    <IconButton
      onClick={handleSortClick}
      sx={{
        p: 0,
        backgroundColor: "transparent",
        "&:hover": { backgroundColor: "transparent" },
      }}
    >
      <Typography variant="body1" sx={{ mr: 0.5, color: "black" }}>
        {language.name}
      </Typography>
      {sortAsc ? (
        <ArrowUpwardIcon sx={{ color: "black" }} />
      ) : (
        <ArrowDownwardIcon sx={{ color: "black" }} />
      )}
    </IconButton>
  )
}

export default SortingBtn