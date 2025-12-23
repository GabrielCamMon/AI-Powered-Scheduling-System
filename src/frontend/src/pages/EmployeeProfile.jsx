import {
  Container,
  Avatar,
  Box,
  Typography,
  Grid,
  Paper,
  Button,
  Select,
  FormControl,
  MenuItem,
  IconButton,
  Divider,
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableRow,
  TableContainer,
  Chip,
} from "@mui/material";
import AccountCircleIcon from "@mui/icons-material/AccountCircle";
import ArrowBackIosIcon from "@mui/icons-material/ArrowBackIos";
import ArrowForwardIosIcon from "@mui/icons-material/ArrowForwardIos";
import { useState } from "react";
import FilterBtn from "../components/FilterBtn";
import ScheduleRow from "../components/ScheduleRow";

const ProfileEmployee = ({language, setLanguage}) => {
  const user = {
    name: "Peter Dahl",
    pronouns: "(he/him)",
    phone: "070 123 45 67",
    email: "peter.dahl@gmail.com",
    address: "Kämpevägen 5, 175 68 Järfälla",
    dob: "1999-02-23",
    emergencyContact: {
      name: "Monica Dahl",
      relation: "mother",
      phone: "070 234 56 78",
    },
    photo: "",
  };

  const [filter, setFilter] = useState("");

  const handlePreviousWeek = () => {};

  const handleNextWeek = () => {};

  const employee = [
    {
      weekNumber: "1",
      shifts: [
        {
          type: "Shift 1",
          time: "17:00-22:00",
          color: "#00CCFF",
          day: "Mon 1",
        },
        {
          type: "Shift 2",
          time: "11:00-17:00",
          color: "#00CCFF",
          day: "Tue 2",
        },
        {
          type: "Shift 1",
          time: "17:00-22:00",
          color: "#00CCFF",
          day: "Wed 3",
        },
        {
          type: "Unavailable",
          time: "All day",
          color: "#CCCCCC",
          day: "Thu 4",
        },
        {
          type: "Shift 2",
          time: "11:00-17:00",
          color: "#00CCFF",
          day: "Fri 5",
        },
        {
          type: "Unavailable",
          time: "All day",
          color: "#CCCCCC",
          day: "Sat 6",
        },
        {
          type: "Shift 1",
          time: "17:00-22:00",
          color: "#00CCFF",
          day: "Sun 7",
        },
      ],
    },
    {
      weekNumber: "2",
      shifts: [
        {
          type: "Unavailable",
          time: "All day",
          color: "#CCCCCC",
          day: "Mon 1",
        },
        {
          type: "Shift 1",
          time: "15:00-22:00",
          color: "#00CCFF",
          day: "Tue 2",
        },
        {
          type: "Shift 2",
          time: "09:00-17:00",
          color: "#00CCFF",
          day: "Wed 3",
        },
        {
          type: "Shift 1",
          time: "17:00-22:00",
          color: "#00CCFF",
          day: "Thu 4",
        },
        {
          type: "Shift 2",
          time: "11:00-17:00",
          color: "#00CCFF",
          day: "Fri 5",
        },
        {
          type: "Unavailable",
          time: "All day",
          color: "#CCCCCC",
          day: "Sat 6",
        },
        {
          type: "Shift 1",
          time: "17:00-22:00",
          color: "#00CCFF",
          day: "Sun 7",
        },
      ],
    },
  ];

  return (
    <Container maxWidth="lg">
      <Box sx={{ my: 4 }}>
        <Box
          sx={{
            display: "flex",
            alignItems: "flex-start",
            gap: 2,
            padding: 2,
          }}
        >
          {user.photo ? (
            <Avatar
              src={user.photo}
              alt={user.name}
              sx={{ width: 160, height: 160, borderRadius: 2 }}
            />
          ) : (
            <Avatar sx={{ width: 160, height: 160, borderRadius: 2 }}>
              <AccountCircleIcon sx={{ fontSize: 160 }} />
            </Avatar>
          )}

          <Paper
            sx={{
              padding: 1.5,
              px: 2,
              backgroundColor: "#F2F2F2",
              borderRadius: 2,
              flexGrow: 1,
              boxShadow: "none",
              height: 135,
              display: "flex",
              flexDirection: "column",
              justifyContent: "space-between",
            }}
          >
            <Grid container spacing={1.5}>
              <Grid
                item
                xs={12}
                display="flex"
                justifyContent="space-between"
                alignItems="center"
              >
                <Typography variant="h6">
                  <Box component="span">{user.name} </Box>
                  <Box component="span" fontWeight={300} fontSize={16}>
                    {user.pronouns}
                  </Box>
                </Typography>

                <Button
                  variant="contained"
                  color="primary"
                  sx={{ textTransform: "none", px: 3 }}
                >
                  {language.edit}
                </Button>
              </Grid>

              <Grid item xs={11} sm={5}>
                <Typography variant="body1" fontWeight={500} sx={{ mb: 0.5 }}>
                  {language.phone}:{" "}
                  <Box component="span" fontWeight={300}>
                    {user.phone}
                  </Box>
                </Typography>

                <Typography variant="body1" fontWeight={500} sx={{ mb: 0.5 }}>
                  {language.email}:
                  <Box component="span" fontWeight={300}>
                    {" "}
                    {user.email}
                  </Box>
                </Typography>
                <Typography variant="body1" fontWeight={500}>
                  {language.address}:
                  <Box component="span" fontWeight={300}>
                    {" "}
                    {user.address}
                  </Box>
                </Typography>
              </Grid>

              <Grid item xs={11} sm={5}>
                <Typography variant="body1" fontWeight={500} sx={{ mb: 0.5 }}>
                  {language.date_of_birth}:
                  <Box component="span" fontWeight={300}>
                    {" "}
                    {user.dob}
                  </Box>
                </Typography>
                <Typography variant="body1" fontWeight={500} sx={{ mb: 0.5 }}>
                  {language.emergency_contact}:
                </Typography>
                <Typography variant="body1" fontWeight={300}>
                  {user.emergencyContact.name}, {user.emergencyContact.relation}
                  , {user.emergencyContact.phone}
                </Typography>
              </Grid>
            </Grid>
          </Paper>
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
        <FilterBtn
              ml={1}
              state={filter}
              setState={setFilter}
              alias={language.all}
              values={["hej"]}
            />
        <Box>
          <IconButton onClick={handlePreviousWeek}>
            <ArrowBackIosIcon />
          </IconButton>
          <IconButton onClick={handleNextWeek}>
            <ArrowForwardIosIcon />
          </IconButton>
        </Box>
      </Box>
      <Divider sx={{ my: 2 }} />

      {employee.map((week) => (
        <TableContainer key={week.weekNumber} sx={{ mt: 3 }}>
          <Table>
            <TableHead>
              <TableRow>
                <TableCell>{language.week + " " + week.weekNumber}</TableCell>
                {week.shifts.map((shift, i) => (
                  <TableCell key={i}>{shift.day}</TableCell>
                ))}
              </TableRow>
            </TableHead>
            <TableBody>
              <TableRow sx={{ borderBottom: "1px solid #ddd" }}>
                <TableCell
                  sx={{
                    display: "flex",
                    alignItems: "center",
                    borderBottom: "none",
                    paddingRight: 8,
                    paddingY: 5,
                  }}
                ></TableCell>
                <ScheduleRow
                  employee={week}
                />
              </TableRow>
            </TableBody>
          </Table>
        </TableContainer>
      ))}
    </Container>
  );
};

export default ProfileEmployee;
