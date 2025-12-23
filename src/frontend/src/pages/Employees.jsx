import { useState, useEffect } from "react";
import {
  Box,
  Container,
  Avatar,
  List,
  Typography,
} from "@mui/material";
import { styled } from "@mui/material/styles";
import TopicComponent from "../components/TopicComponent";
import SortingBtn from "../components/SortingBtn";
import FilterBtn from "../components/FilterBtn";
import EmployeeCounter from "../components/EmployeeCounter";
import EmployeeRow from "../components/EmployeeRow";
import { applyFilterEmployee, getFilterTypesEmployee, sortByName } from "../utills/utils";
import RedirectButton from "../routers/RedirectButton";
import { getEmployeesByEmployerId } from "../utills/utils";

const StyledAvatar = styled(Avatar)(() => ({
  width: 97,
  height: 97,
  borderRadius: "8px",
  marginRight: 16,
}));

const Employees = ({ language, setLanguage }) => {
  const [filterLocation, setFilterLocation] = useState("");
  const [filterTitle, setFilterTitle] = useState("");
  const [filterAvailability, setFilterAvailability] = useState("");
  const [sortAsc, setSortAsc] = useState(true);
  const [employees, setEmployees] = useState([]);

  useEffect(() => {
    const fetchEmployees = () => {
      getEmployeesByEmployerId("EM1").then((res) => {
        const employeeData = res.data.map((employee) => ({
          id: employee.employee_id,
          name: employee.name,
          pronouns: "they/them", // Default value as pronouns are not provided in the data
          status: employee.role,
          location: employee.location || "Unknown", // Default value if location is not available
          title: employee.role,
          avatarUrl: "", // Placeholder for avatar URL
          availability: employee.weekly_availability[0]?.type || "Unknown", // Assuming weekly_availability is an array
        }));
        setEmployees(employeeData);
      });
    };

    fetchEmployees(); // Initial fetch

    const intervalId = setInterval(fetchEmployees, 10000); // Poll every 10 seconds

    return () => clearInterval(intervalId); // Clean up on unmount
  }, []);

  let filterValues = {
    location: getFilterTypesEmployee(employees, "location"),
    title: getFilterTypesEmployee(employees, "title"),
    availability: getFilterTypesEmployee(employees, "availability"),
  };

  let filteredEmployeeList = applyFilterEmployee(employees, {
    location: filterLocation,
    title: filterTitle,
    availability: filterAvailability,
  });

  const totalEmployees = employees.length;
  const filteredEmployeesCount = filteredEmployeeList.length;

  let alphabeticalList = sortByName(filteredEmployeeList);
  if (!sortAsc) {
    alphabeticalList = alphabeticalList.reverse();
  }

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
          <TopicComponent
            topic={language.manage_your_employees}
            subtopic={language.let_me_know_for_help}
          />
          <RedirectButton
            to="/employees/addemployees"
            text={language.add_employee}
          />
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
          <SortingBtn
            language={language}
            sortAsc={sortAsc}
            setSortAsc={setSortAsc}
          />

          {/* Filter Selects */}
          <FilterBtn
            ml={1}
            state={filterLocation}
            setState={setFilterLocation}
            alias={language.location}
            values={filterValues.location}
          />

          <FilterBtn
            ml={0.5}
            state={filterTitle}
            setState={setFilterTitle}
            alias={language.title}
            values={filterValues.title}
          />

          <FilterBtn
            ml={0.5}
            state={filterAvailability}
            setState={setFilterAvailability}
            alias={language.availability}
            values={filterValues.availability}
          />

          {/* Employee counter */}
          <EmployeeCounter
            filteredEmployeesCount={filteredEmployeesCount}
            totalEmployees={totalEmployees}
            language={language}
          />
        </Box>

        {alphabeticalList.length === 0 ? (
          <Typography variant="h6" align="center" sx={{ mt: 4 }}>
            No employees found, ask the chat to add employees
          </Typography>
        ) : (
          <List>
            {alphabeticalList.map((employee, i) => {
              return (
                <EmployeeRow
                  key={i}
                  employee={employee}
                  language={language}
                  StyledAvatar={StyledAvatar}
                />
              );
            })}
          </List>
        )}
      </Box>
    </Container>
  );
};

export default Employees;