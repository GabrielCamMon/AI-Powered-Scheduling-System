import {
  Typography,
} from "@mui/material";

function EmployeeCounter({filteredEmployeesCount, totalEmployees, language}) {
  return (
    <Typography
      variant="body2"
      sx={{
        color: "#999",
        ml: "auto",
        whiteSpace: "nowrap",
      }}
    >
      {filteredEmployeesCount} / {totalEmployees} {language.employees}
    </Typography>
  )
}

export default EmployeeCounter