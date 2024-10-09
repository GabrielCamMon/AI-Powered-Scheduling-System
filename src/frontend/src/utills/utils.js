const sendRequest = async (met, server = "8000", route, dat, params = []) => {
  const query = params.map(param => {
    const key = Object.keys(param)[0];
    const value = param[key];
    return `${encodeURIComponent(key)}=${encodeURIComponent(value)}`;
  }).join('&');
  const url = "http://localhost:" + server + route + "?" + query;
  if (met === "GET") {
    try {
      const response = await fetch(url, {
        method: met,
        headers: {
          'Content-Type': 'application/json',
        }
      });
      const data = await response.json();
      return { success: response.ok, data: data };
    } catch (error) {
      console.error(error);
    }

  }
  else if (met === "PUT") {
    try {
      const response = await fetch(url, {
        method: met,
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(dat ? dat : "")
      });
      const data = await response.json();
      return { success: response.ok, data: data };
    } catch (error) {
      console.error(error);
    }
  }
  else if (met === "POST") {
    try {
      const response = await fetch(url, {
        method: met,
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(dat ? dat : "")
      });
      const data = await response.json();
      return { success: response.ok, data: data };
    } catch (error) {
      console.error(error);
    }
  }
  else if (met === "PATCH") {
    try {
      const response = await fetch(url, {
        method: met,
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(dat ? dat : "")
      });
      const data = await response.json();
      return { success: response.ok, data: data };
    } catch (error) {
      console.error(error);
    }
  }
  else if (met === "DELETE") {
    try {
      const response = await fetch(url, {
        method: met,
        headers: {
          'Content-Type': 'application/json'
        },
        body: dat ? JSON.stringify(dat) : null  // Optional body for DELETE
      });
      if (response.ok) {
        return { success: true, data: "Resource deleted successfully" };
      } else {
        const errorData = await response.json();
        return { success: false, data: errorData };
      }
    } catch (error) {
      console.error(error);
    }
  }
}

const addEmployee = async (employee) => {
  return await sendRequest("POST", "8000", "/employees", employee);
}

const filterEmployeesList = async (filters) => {
  return await sendRequest("GET", "8000", "/employees", null, filters);
}

const sortEmployeeList = async (sortParams) => {
  return await sendRequest("GET", "8000", "/employees", null, sortParams);
}

const filterSchedule = async (filters) => {
  return await sendRequest("GET", "8000", "/schedules", null, filters);
}

const generalPagination = async (endpoint, page, pageSize) => {
  return await sendRequest("GET", "8000", endpoint, null, [{ page }, { pageSize }]);
}

const exportScheduleAsPDF = async (scheduleId) => {
  // This function might need to be implemented on the backend
  // For now, we'll just fetch the schedule data
  return await sendRequest("GET", "8000", `/schedules/${scheduleId}`);
}

const readAllEmployees = async () => {
  return await sendRequest("GET", "8000", "/employees");
}
const getEmployeesByEmployerId = async (employerId) => {
  return await sendRequest("GET", "8000", `/employees/employer/${employerId}`);
}

const updateUser = async (userId, userData) => {
  return await sendRequest("PUT", "8000", `/employees/${userId}`, userData);
}

const readScheduleEmployee = async (employeeId) => {
  // Assuming there's an endpoint for employee schedules
  return await sendRequest("GET", "8000", `/employees/${employeeId}/schedule`);
}

const generateSchedule = async (scheduleData) => {
  return await sendRequest("POST", "8000", `/generate-schedule?schedule_id=${scheduleData}`);
}

const getSchedulesByEmployerId = async (em) => {
  return await sendRequest("GET", "8000", `/schedules/${em}`);
}

const getFilterTypesEmployee = (employees, type) => {
  return [...new Set(employees.map(employee => employee[type]))]
}

const sortByName = (employees) => {
  return employees.sort((a, b) => a.name.localeCompare(b.name));
};

const applyFilterEmployee = (employees, filter) => {
  let filteredEmployeeList = [];
  let filterTypes = Object.keys(filter);
  employees.forEach(employee => {
    let passedFilters = 0;
    filterTypes.forEach((filterType) => {
      if (filter[filterType] === "" || filter[filterType] === employee[filterType]) {
        passedFilters++;
      }
      if (passedFilters === filterTypes.length) {
        filteredEmployeeList.push(employee);
      }
    })
  });
  return filteredEmployeeList;
}

const openAIChat = () => {
  document.getElementById("open-chat-button").click();
}

export {
  sendRequest,
  addEmployee,
  filterEmployeesList,
  sortEmployeeList,
  filterSchedule,
  generalPagination,
  exportScheduleAsPDF,
  readAllEmployees,
  updateUser,
  readScheduleEmployee,
  generateSchedule,
  getFilterTypesEmployee,
  sortByName,
  applyFilterEmployee,
  openAIChat,
  getSchedulesByEmployerId,
  getEmployeesByEmployerId
}