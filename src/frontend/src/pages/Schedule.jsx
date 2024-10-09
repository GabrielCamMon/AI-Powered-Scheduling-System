import { useEffect, useState } from "react";
import {
  Box,
  Container,
  Button,
  IconButton,
} from "@mui/material";
import ArrowBackIosIcon from "@mui/icons-material/ArrowBackIos";
import ArrowForwardIosIcon from "@mui/icons-material/ArrowForwardIos";
import { generateSchedule, getSchedulesByEmployerId, readAllEmployees, sendRequest } from "../utills/utils";
import TopicComponent from "../components/TopicComponent";
import RedirectButton from "../routers/RedirectButton";
import FilterBtn from "../components/FilterBtn";
import ScheduleComponent from "../components/ScheduleComponent";
import Dropdown from "../components/Dropdown";



const oldemployees = [
  {
    name: "Olivia Engström",
    shifts: [
      { type: "Shift 1", time: "17:00-22:00", color: "#00CCFF" },
      { type: "Shift 2", time: "11:00-17:00", color: "#00CCFF" },
      { type: "Shift 1", time: "17:00-22:00", color: "#00CCFF" },
      { type: "Unavailable", time: "All day", color: "#CCCCCC" },
      { type: "Shift 2", time: "11:00-17:00", color: "#00CCFF" },
      { type: "Unavailable", time: "All day", color: "#CCCCCC" },
      { type: "Shift 1", time: "17:00-22:00", color: "#00CCFF" },
    ],
    image: "", // URL da imagem (vazia para teste)
  },
  {
    name: "Ibrahim Ali",
    shifts: [
      { type: "Shift 2", time: "11:00-17:00", color: "#00CCFF" },
      { type: "Shift 1", time: "17:00-22:00", color: "#00CCFF" },
      { type: "Unavailable", time: "All day", color: "#CCCCCC" },
      { type: "Shift 2", time: "11:00-17:00", color: "#00CCFF" },
      { type: "Shift 1", time: "17:00-22:00", color: "#00CCFF" },
      { type: "Unavailable", time: "All day", color: "#CCCCCC" },
      { type: "Shift 1", time: "11:00-17:00", color: "#00CCFF" },
    ],
    image: "https://via.placeholder.com/40",
  },
  {
    name: "Irma Torres",
    shifts: [
      { type: "Unavailable", time: "All day", color: "#CCCCCC" },
      { type: "Shift 1", time: "17:00-22:00", color: "#00CCFF" },
      { type: "Shift 2", time: "11:00-17:00", color: "#00CCFF" },
      { type: "Unavailable", time: "All day", color: "#CCCCCC" },
      { type: "Shift 2", time: "11:00-17:00", color: "#00CCFF" },
      { type: "Shift 1", time: "17:00-22:00", color: "#00CCFF" },
      { type: "Unavailable", time: "All day", color: "#CCCCCC" },
    ],
    image: "",
  },
  {
    name: "Peter Dahl",
    shifts: [
      { type: "Shift 1", time: "11:00-17:00", color: "#00CCFF" },
      { type: "Shift 2", time: "17:00-22:00", color: "#00CCFF" },
      { type: "Shift 1", time: "11:00-17:00", color: "#00CCFF" },
      { type: "Shift 2", time: "17:00-22:00", color: "#00CCFF" },
      { type: "Unavailable", time: "All day", color: "#CCCCCC" },
      { type: "Shift 1", time: "11:00-17:00", color: "#00CCFF" },
      { type: "Shift 2", time: "17:00-22:00", color: "#00CCFF" },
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
  const [schedule, setSchedule] = useState(oldemployees);
  const [filter, setFilter] = useState([]);
  const [selectedWeek, setSelectedWeek] = useState(1);
  const [currentWeekRange, setCurrentWeekRange] = useState([1, 2, 3, 4]);
  const [scheduleId, setScheduleId] = useState("41af9ab1-e335-4cd6-9086-0f76f2c9177d")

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

  useEffect(() => {
    /*
    getSchedulesByEmployerId("EM1").then((res) =>{
      console.log("EM1")
      console.log(res)
      console.log("EM1")
      console.log(res)
      const ems = res.data.map(schedule => schedule.schedule_id)
      console.log(ems)
      setFilter(ems)
    })
      */
    generateSchedule(scheduleId).then((res) => {
      console.log("aa", res)
    })
  }, [])

  console.log("hej", filter)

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
          <TopicComponent
            topic={language.manage_your_schedule}
            subtopic={language.how_would_you_schedule}
          />
          <Box
            sx={{
              display: "flex",
              justifyContent: "space-between",
              alignItems: "center",
            }}
          >
            <Button onClick={() => readAllEmployees()}>Fetch Employees</Button>
            <RedirectButton
              to="/employees/addemployees"
              text={language.add_employee}
            />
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
            {/*<Dropdown
              ml={1}
              state={filter}
              setState={setFilter}
              alias={language.schedules}
              values={[scheduleId]}
            />*/}
            {
              scheduleId
            }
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

        <ScheduleComponent
          schedule={schedule}
          language={language}
          weeknumber={selectedWeek}
        />
      </Box>
    </Container>
  );
};

export default ScheduleScreen;
