import {
  Box,
  Typography
} from "@mui/material";

function TopicComponent({topic, subtopic}) {
  console.log(subtopic)
  if (subtopic) {
    return (
      <Box>
        <Typography variant="h5" gutterBottom sx={{ fontWeight: "bold" }}>
          {topic}
        </Typography>
        <Typography
          variant="subtitle1"
          gutterBottom
          sx={{ color: "#666", mt: "-8px" }}
        >
          {subtopic}
        </Typography>
      </Box>
    )
  }
  else {
    return (
      <Typography variant="h4" gutterBottom>
        {topic}
      </Typography>
    )
  }
}

export default TopicComponent