const sendRequest = async (met, server="8000", route, dat, params=[]) => {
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
      return  {success: response.ok, data: data};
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
      return  {success: response.ok, data: data};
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
      return  {success: response.ok, data: data};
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
      return  {success: response.ok, data: data};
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

const addEmployee = () => {

}

const filterEmployeesList = () => {

}

const sortEmployeeList = () => {

}

const filterSchedule = () => {

}

const generalPagination = () => {

}

const exportScheduleAsPDF = () => {

}

const readAllEmployees = () => {

}

const updateUser = () => {

}

const readScheduleEmployee = () => {
  
}

export {
  sendRequest
}