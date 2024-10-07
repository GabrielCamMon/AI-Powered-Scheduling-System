import { useState } from "react";
import {
  Box,
  Container,
  Typography,
  Button,
  Select,
  MenuItem,
  FormControl,
  IconButton,
  Avatar,
  List,
  ListItem,
  ListItemAvatar,
  ListItemText,
} from "@mui/material";
import ArrowUpwardIcon from "@mui/icons-material/ArrowUpward";
import ArrowDownwardIcon from "@mui/icons-material/ArrowDownward";
import PersonIcon from "@mui/icons-material/Person";
import { styled } from "@mui/material/styles";

const employees = [
  {
    id: 1,
    name: "Irma Torres",
    pronouns: "she/her",
    status: "In-store, The Store",
    location: "Stockholm, Sverige",
    avatarUrl: "",
  },
  {
    id: 2,
    name: "John Doe",
    pronouns: "he/him",
    status: "Remote",
    location: "London, UK",
    avatarUrl: "",
  },
];

const StyledAvatar = styled(Avatar)(() => ({
  width: 97,
  height: 97,
  borderRadius: "8px",
  marginRight: 16,
}));

const Employees = ({language, setLanguage}) => {
  const [filterName, setFilterName] = useState("");
  const [filterLocation, setFilterLocation] = useState("");
  const [filterTitle, setFilterTitle] = useState("");
  const [filterAvailability, setFilterAvailability] = useState("");
  const [sortAsc, setSortAsc] = useState(true);

  const totalEmployees = 54;
  const filteredEmployeesCount = employees.length;

  const handleSortClick = () => {
    setSortAsc((prev) => !prev);
    console.log("Sorting by name", sortAsc ? "ascending" : "descending");
  };

  return (
    <Container maxWidth="lg">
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
              {language.manage_your_employees}
            </Typography>
            <Typography
              variant="subtitle1"
              gutterBottom
              sx={{ color: "#666", mt: "-8px" }}
            >
              {language.let_me_know_for_help}
            </Typography>
          </Box>
          <Box>
            <Button
              variant="contained"
              color="primary"
              onClick={() => console.log("Add Employee clicked")}
              sx={{ textTransform: "none", mr: 1 }}
            >
              {language.add_employee}
            </Button>
          </Box>
        </Box>
        <Box
          sx={{
            display: "flex",
            justifyContent: "flex-start",
            alignItems: "center",
            mt: 2,
            mb: 3,
          }}
        >
          {/* Sort Button */}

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

          {/* Filter Selects */}
          <FormControl sx={{ ml: 1 }}>
            <Select
              value={filterLocation}
              onChange={(e) => setFilterLocation(e.target.value)}
              displayEmpty
              sx={{
                backgroundColor: "transparent",
                border: "none",
                "& .MuiOutlinedInput-notchedOutline": { border: 0 },
                "&:hover .MuiOutlinedInput-notchedOutline": { border: 0 },
              }}
              inputProps={{ "aria-label": "Location" }}
            >
              <MenuItem value="">
                <em>{language.location}</em>
              </MenuItem>
              <MenuItem value="New York">New York</MenuItem>
              <MenuItem value="London">London</MenuItem>
              <MenuItem value="Tokyo">Tokyo</MenuItem>
            </Select>
          </FormControl>

          <FormControl sx={{ ml: 0.5 }}>
            <Select
              value={filterTitle}
              onChange={(e) => setFilterTitle(e.target.value)}
              displayEmpty
              sx={{
                backgroundColor: "transparent",
                border: "none",
                "& .MuiOutlinedInput-notchedOutline": { border: 0 },
                "&:hover .MuiOutlinedInput-notchedOutline": { border: 0 },
              }}
              inputProps={{ "aria-label": "Title" }}
            >
              <MenuItem value="">
                <em>{language.title}</em>
              </MenuItem>
              <MenuItem value="Engineer">Engineer</MenuItem>
              <MenuItem value="Manager">Manager</MenuItem>
              <MenuItem value="Designer">Designer</MenuItem>
            </Select>
          </FormControl>

          <FormControl sx={{ ml: 0.5 }}>
            <Select
              value={filterAvailability}
              onChange={(e) => setFilterAvailability(e.target.value)}
              displayEmpty
              sx={{
                backgroundColor: "transparent",
                border: "none",
                "& .MuiOutlinedInput-notchedOutline": { border: 0 },
                "&:hover .MuiOutlinedInput-notchedOutline": { border: 0 },
              }}
              inputProps={{ "aria-label": "Availability" }}
            >
              <MenuItem value="">
                <em>{language.availability}</em>
              </MenuItem>
              <MenuItem value="Full-time">Full-time</MenuItem>
              <MenuItem value="Part-time">Part-time</MenuItem>
              <MenuItem value="Freelance">Freelance</MenuItem>
            </Select>
          </FormControl>

          <Typography
            variant="body2"
            sx={{
              color: "#999",
              ml: "auto",
              whiteSpace: "nowrap",
            }}
          >
            {filteredEmployeesCount} / {totalEmployees} employees
          </Typography>
        </Box>

        <List>
          {employees.map((employee) => (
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
              <Box>
                <Button
                  variant="contained"
                  sx={{
                    backgroundColor: "#F594B4",
                    color: "black",
                    textTransform: "none",
                    "&:hover": {
                      backgroundColor: "#f582a0",
                    },
                    mr: 2,
                  }}
                >
                  Profile
                </Button>
              </Box>
            </ListItem>
          ))}
        </List>
      </Box>
    </Container>
  );
};

export default Employees;
