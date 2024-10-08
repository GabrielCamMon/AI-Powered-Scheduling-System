import { useEffect, useState } from "react";
import {
  Box,
  Container,
  Typography,
  Button,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  Avatar,
  Chip,
  MenuItem,
  Select,
  FormControl,
  IconButton,
} from "@mui/material";
import { Person as PersonIcon } from "@mui/icons-material";
import ArrowBackIosIcon from "@mui/icons-material/ArrowBackIos";
import ArrowForwardIosIcon from "@mui/icons-material/ArrowForwardIos";
import { readAllEmployees } from "../utills/utils";



const employees = [
  {
    name: "Olivia Engström",
    shifts: [
      { type: "Shift 1", time: "17:00-22:00", color: "#CCCCCC" },
      { type: "Shift 2", time: "11:00-17:00", color: "#FFB100" },
      { type: "Shift 1", time: "17:00-22:00", color: "#CCCCCC" },
      { type: "Unavailable", time: "All day", color: "#006C68" },
      { type: "Shift 2", time: "11:00-17:00", color: "#FFB100" },
      { type: "Unavailable", time: "All day", color: "#006C68" },
      { type: "Shift 1", time: "17:00-22:00", color: "#CCCCCC" },
    ],
    image: "", // URL da imagem (vazia para teste)
  },
  {
    name: "Ibrahim Ali",
    shifts: [
      { type: "Shift 2", time: "11:00-17:00", color: "#FFB100" },
      { type: "Shift 1", time: "17:00-22:00", color: "#CCCCCC" },
      { type: "Unavailable", time: "All day", color: "#006C68" },
      { type: "Shift 2", time: "11:00-17:00", color: "#FFB100" },
      { type: "Shift 1", time: "17:00-22:00", color: "#CCCCCC" },
      { type: "Unavailable", time: "All day", color: "#006C68" },
      { type: "Shift 1", time: "11:00-17:00", color: "#FFB100" },
    ],
    image: "https://via.placeholder.com/40",
  },
  {
    name: "Irma Torres",
    shifts: [
      { type: "Unavailable", time: "All day", color: "#006C68" },
      { type: "Shift 1", time: "17:00-22:00", color: "#CCCCCC" },
      { type: "Shift 2", time: "11:00-17:00", color: "#FFB100" },
      { type: "Unavailable", time: "All day", color: "#006C68" },
      { type: "Shift 2", time: "11:00-17:00", color: "#FFB100" },
      { type: "Shift 1", time: "17:00-22:00", color: "#CCCCCC" },
      { type: "Unavailable", time: "All day", color: "#006C68" },
    ],
    image: "",
  },
  {
    name: "Peter Dahl",
    shifts: [
      { type: "Shift 1", time: "11:00-17:00", color: "#CCCCCC" },
      { type: "Shift 2", time: "17:00-22:00", color: "#FFB100" },
      { type: "Shift 1", time: "11:00-17:00", color: "#CCCCCC" },
      { type: "Shift 2", time: "17:00-22:00", color: "#FFB100" },
      { type: "Unavailable", time: "All day", color: "#006C68" },
      { type: "Shift 1", time: "11:00-17:00", color: "#CCCCCC" },
      { type: "Shift 2", time: "17:00-22:00", color: "#FFB100" },
    ],
    image: "https://via.placeholder.com/40",
  },
];
const fetchEmployees = async () => {
  const response = await readAllEmployees();
  if (response.success) {
    setEmployees(response.data);
  } else {
    console.error("Failed to fetch employees:", response.data);
  }
};
const ScheduleScreen = ({ language, setLanguage }) => {
  const [schedule, setSchedule] = useState(employees);
  const [filter, setFilter] = useState("");
  const [monthYear, setMonthYear] = useState("Jun 2024");
  const [selectedWeek, setSelectedWeek] = useState(1);
  const [currentWeekRange, setCurrentWeekRange] = useState([1, 2, 3, 4]);

  const handleAddEmployee = () => {
    console.log("Add employee clicked");
  };

  const handleExport = () => {
    console.log("Export schedule clicked");
  };

  const handlePreviousWeek = () => {
    const newRange = currentWeekRange.map((week) => week - 1);
    if (newRange[0] >= 1) {
      setCurrentWeekRange(newRange);
    }
  };

  const handleNextWeek = () => {
    const newRange = currentWeekRange.map((week) => week + 1);
    setCurrentWeekRange(newRange);
  };

  return (
    <Container maxWidth>
      <Box sx={{ my: 4 }}>
        <Box
          sx={{
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
          }}
        >
          <Box>
            <Typography variant="h5" gutterBottom sx={{ fontWeight: "bold" }}>
              {language.manage_your_schedule}
            </Typography>
            <Typography variant="subtitle1" gutterBottom>
              {language.how_would_you_schedule}
            </Typography>
          </Box>
          <Box>
            <Button onClick={() => readAllEmployees()}>Fetch Employees</Button>
            <Button
              variant="contained"
              color="primary"
              onClick={handleAddEmployee}
              sx={{ textTransform: "none", mr: 1 }}
            >
              {language.add_employee}
            </Button>
            <Button
              variant="outlined"
              color="primary"
              onClick={handleExport}
              sx={{ textTransform: "none" }}
            >
              {language.export_schedule}
            </Button>
          </Box>
        </Box>

        <Box
          sx={{
            display: "flex",
            justifyContent: "space-between",
            mt: 2,
            mb: 3,
          }}
        >
          <Box>
            <FormControl>
              <Select
                value={filter}
                onChange={(e) => setFilter(e.target.value)}
                displayEmpty
                sx={{
                  backgroundColor: "transparent",
                  border: "none",
                  boxShadow: "none",
                  "& .MuiOutlinedInput-notchedOutline": { border: 0 },
                }}
                renderValue={(selected) => (selected ? selected : "Filter")}
              >
                <MenuItem value="">
                  <em>{language.all}</em>
                </MenuItem>
                <MenuItem value="Shift 1">Shift 1</MenuItem>
                <MenuItem value="Shift 2">Shift 2</MenuItem>
                <MenuItem value="Unavailable">Unavailable</MenuItem>
              </Select>
            </FormControl>

            <FormControl>
              <Select
                value={monthYear}
                onChange={(e) => setMonthYear(e.target.value)}
                sx={{
                  backgroundColor: "transparent",
                  border: "none",
                  boxShadow: "none",
                  "& .MuiOutlinedInput-notchedOutline": { border: 0 },
                }}
              >
                <MenuItem value="Jun 2024">Jun 2024</MenuItem>
                <MenuItem value="Jul 2024">Jul 2024</MenuItem>
                <MenuItem value="Aug 2024">Aug 2024</MenuItem>
              </Select>
            </FormControl>
          </Box>
          <Box>
            {currentWeekRange.map((week) => (
              <Button
                key={week}
                onClick={() => setSelectedWeek(week)}
                sx={{
                  color: "black",
                  textTransform: "none",
                  borderBottom:
                    selectedWeek === week ? "2px solid #F594B4" : "none",
                  borderRadius: 0,
                  padding: "6px 12px",
                  minWidth: "60px",
                }}
              >
                {language.week + " " + week}
              </Button>
            ))}
            <IconButton onClick={handlePreviousWeek}>
              <ArrowBackIosIcon />
            </IconButton>
            <IconButton onClick={handleNextWeek}>
              <ArrowForwardIosIcon />
            </IconButton>
          </Box>
        </Box>

        <TableContainer
          component={Paper}
          sx={{
            mt: 3
          }}
        >
          <Table>
            <TableHead>
              <TableRow>
                <TableCell>Week</TableCell>
                <TableCell>Mon 1</TableCell>
                <TableCell>Tue 2</TableCell>
                <TableCell>Wed 3</TableCell>
                <TableCell>Thu 4</TableCell>
                <TableCell>Fri 5</TableCell>
                <TableCell>Sat 6</TableCell>
                <TableCell>Sun 7</TableCell>
              </TableRow>
            </TableHead>
            <TableBody>
              {schedule.map((employee, index) => (
                <TableRow key={index} sx={{ borderBottom: "1px solid #ddd" }}>
                  <TableCell
                    sx={{
                      display: "flex",
                      alignItems: "center",
                      borderBottom: "none",
                      paddingRight: 0,
                    }}
                  >
                    <Avatar
                      alt={employee.name}
                      src={employee.image || undefined}
                      sx={{ width: 40, height: 40, mr: 1, borderRadius: 0 }}
                    >
                      <PersonIcon />
                    </Avatar>
                    {employee.name}
                  </TableCell>
                  {employee.shifts.map((shift, i) => (
                    <TableCell key={i} sx={{ padding: 0, margin: 0 }}>
                      <Chip
                        label={
                          <>
                            <div>{shift.type}</div>
                            <div style={{ color: "gray" }}>{shift.time}</div>
                          </>
                        }
                        sx={{
                          height: "auto",
                          width: "120px",
                          fontSize: "16px",
                          backgroundColor: `${shift.color}26`,
                          border: `2px solid ${shift.color}`,
                          borderRadius: "8px",
                          paddingY: 0.5,
                          margin: 0
                        }}
                      />
                    </TableCell>
                  ))}
                </TableRow>
              ))}
            </TableBody>
          </Table>
        </TableContainer>
      </Box>
    </Container>
  );
};

export default ScheduleScreen;
