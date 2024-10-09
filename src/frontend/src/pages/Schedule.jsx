import { useEffect, useState } from "react";
import {
  Box,
  Container,
  Button,
  IconButton,
} from "@mui/material";
import ArrowBackIosIcon from "@mui/icons-material/ArrowBackIos";
import ArrowForwardIosIcon from "@mui/icons-material/ArrowForwardIos";
import { generateSchedule, getSchedulesByEmployerId, readAllEmployees, getEmployeesByEmployerId, sendRequest } from "../utills/utils";
import TopicComponent from "../components/TopicComponent";
import RedirectButton from "../routers/RedirectButton";
import FilterBtn from "../components/FilterBtn";
import ScheduleComponent from "../components/ScheduleComponent";
import Dropdown from "../components/Dropdown";

const ScheduleScreen = ({ language, setLanguage }) => {
  const [employees, setEmployees] = useState([]);
  const [filter, setFilter] = useState([]);
  const [selectedWeek, setSelectedWeek] = useState(1);
  const [currentWeekRange, setCurrentWeekRange] = useState([1, 2, 3, 4]);
  const [scheduleId, setScheduleId] = useState("01837d1b-03e6-4108-80e6-36974c355d67");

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

  const fetchEmployees = async () => {
    try {
      const response = await getEmployeesByEmployerId("EM1");
      if (response.success) {
        setEmployees(response.data);
      } else {
        console.error("Failed to fetch employees:", response.data);
      }
    } catch (error) {
      console.error("Error fetching employees:", error);
    }
  };

  useEffect(() => {
    fetchEmployees();
    // const intervalId = setInterval(fetchEmployees, 10000); // Poll every 10 seconds
    // return () => clearInterval(intervalId); // Clean up on unmount
  }, [scheduleId]);

  const convertToScheduleFormat = (employees) => {
    const daysOfWeek = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'];
    return employees.map(employee => ({
      name: employee.name,
      shifts: daysOfWeek.map(day => {
        const dayAvailability = employee.weekly_availability[0].availabilities.find(a => a.day === day);
        if (dayAvailability) {
          const availableShift = dayAvailability.shift_availability.findIndex(available => available);
          if (availableShift !== -1) {
            return { type: `Shift ${availableShift + 1}`, time: "TBD", color: "#00CCFF" };
          }
        }
        return { type: "Unavailable", time: "All day", color: "#CCCCCC" };
      }),
      image: "", // You might want to add an image field to your employee data structure
    }));
  };

  return (
    <Container maxWidth>
      <Box sx={{ my: 4 }}>
        <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <TopicComponent
            topic={language.manage_your_schedule}
            subtopic={language.how_would_you_schedule}
          />
          <Box sx={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
            <Button onClick={fetchEmployees}>Fetch Employees</Button>
            <RedirectButton to="/employees/addemployees" text={language.add_employee} />
            <Button variant="outlined" color="primary" onClick={handleExport} sx={{ textTransform: "none" }}>
              {language.export_schedule}
            </Button>
          </Box>
        </Box>

        <Box sx={{ display: "flex", justifyContent: "space-between", mt: 2, mb: 3 }}>
          <Box>
            {scheduleId}
          </Box>
          <Box>
            {currentWeekRange.map((week) => (
              <Button
                key={week}
                onClick={() => setSelectedWeek(week)}
                sx={{
                  color: "black",
                  textTransform: "none",
                  borderBottom: selectedWeek === week ? "2px solid #F594B4" : "none",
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

        <ScheduleComponent
          schedule={convertToScheduleFormat(employees)}
          language={language}
          weeknumber={selectedWeek}
        />
      </Box>
    </Container>
  );
};

export default ScheduleScreen;