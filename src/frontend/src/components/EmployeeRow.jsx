import {
  Box,
  Typography,
  Button,
  ListItem,
  ListItemAvatar,
  ListItemText,
} from "@mui/material";
import PersonIcon from "@mui/icons-material/Person";
import RedirectButton from "../routers/RedirectButton";

function EmployeeRow({employee, language, StyledAvatar}) {
  return (
    <ListItem
      key={employee.id}
      sx={{
        backgroundColor: "#F2F2F2",
        mb: 1,
        borderRadius: "8px",
        display: "flex",
        justifyContent: "space-between",
        padding: 1,
      }}
    >
      <Box sx={{ display: "flex", alignItems: "center" }}>
        <ListItemAvatar>
          <StyledAvatar src={employee.avatarUrl} alt={employee.name}>
            <PersonIcon />
          </StyledAvatar>
        </ListItemAvatar>
        <ListItemText
          primary={
            <Box>
              <Typography
                variant="body1"
                sx={{ fontWeight: "bold", mb: 0.5 }}
              >
                {employee.name}{" "}
                <Typography
                  component="span"
                  variant="body2"
                  sx={{ color: "#666666" }}
                >
                  ({employee.pronouns})
                </Typography>
              </Typography>
              <Typography
                variant="body2"
                sx={{ color: "#666666", mb: 0.5 }}
              >
                {employee.status}
              </Typography>
              <Typography variant="body2" sx={{ color: "#666666" }}>
                {employee.location}
              </Typography>
            </Box>
          }
        />
      </Box>
      <RedirectButton
        to="/employees/employeeprofile"
        text={language.profile}
      />
    </ListItem>
  )
}

export default EmployeeRow