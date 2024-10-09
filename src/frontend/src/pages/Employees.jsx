import { useState, useEffect } from "react";
import {
  Box,
  Container,
  Avatar,
  List,
} from "@mui/material";
import { styled } from "@mui/material/styles";
import TopicComponent from "../components/TopicComponent";
import SortingBtn from "../components/SortingBtn";
import FilterBtn from "../components/FilterBtn";
import EmployeeCounter from "../components/EmployeeCounter";
import EmployeeRow from "../components/EmployeeRow";
import { applyFilterEmployee, getFilterTypesEmployee, sortByName } from "../utills/utils";
import RedirectButton from "../routers/RedirectButton";
import { getEmployeesByEmployerId, readAllEmployees, sendRequest } from "../utills/utils";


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
  useEffect(() => {
    getEmployeesByEmployerId("EM1").then((res) => {
      console.log(res)
      const ems = res.data.map(employee => employee.employee_id)
      console.log(ems)
      //setFilter(ems)
    })
  }, [])
  const employees = [
    {
      id: 1,
      name: "Irma Torres",
      pronouns: "she/her",
      status: "In-store, The Store",
      location: "Stockholm, Sverige",
      title: "CMO",
      avatarUrl: "",
      availability: "Full-time"
    },
    {
      id: 2,
      name: "John Doe",
      pronouns: "he/him",
      status: "Remote",
      location: "London, UK",
      title: "CFO",
      avatarUrl: "",
      availability: "Part-time"
    },
    {
      id: 3,
      name: "John Does",
      pronouns: "he/him",
      status: "Remote",
      location: "London, UK",
      title: "CTO",
      avatarUrl: "",
      availability: "Freelance"
    },
  ];

  let filterValues = {
    location: getFilterTypesEmployee(employees, "location"),
    title: getFilterTypesEmployee(employees, "title"),
    availability: getFilterTypesEmployee(employees, "availability")
  }

  let filteredEmployeeList = applyFilterEmployee(employees, {
    location: filterLocation,
    title: filterTitle,
    availability: filterAvailability
  })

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

        <List>
          {alphabeticalList.map((employee, i) => {
            return (
              <EmployeeRow
                key={i}
                employee={employee}
                language={language}
                StyledAvatar={StyledAvatar}
              />
            )
          })}
        </List>

      </Box>
    </Container>
  );
};

export default Employees;
