import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import Home from "../pages/Home";
import EmployeesForm from "../pages/EmployeesForm";
import Schedule from "../pages/Schedule";
import Employees from "../pages/Employees";
import EmployeeProfile from "../pages/EmployeeProfile";

import NotFound from "../pages/Notfound";

import languages from "../assets/jsons/languages.json"
import { useState } from "react";

const AppRoutes = ({nr}) => {
  const [lang, setLang] = useState("en");
  const language = languages[lang];

  return (
    <Router>
    <Routes>
      <Route 
        path="/"
        element={
          <Home 
            language={language}
            setLang={setLang}
          />
        } 
      />
      <Route
        path="/addemployees"
        element={
          <EmployeesForm
            language={language}
            setLang={setLang}
          />
        } 
      />
      <Route 
        path="/employees"
        element={
          <Employees
            language={language}
            setLang={setLang}
          />
        }
      />
      <Route
        path="/schedule" 
        element={
          <Schedule
            language={language}
            setLang={setLang}
          />
        }
      />
      <Route 
        path="/employeeprofile"
        element={
          <EmployeeProfile
            language={language}
            setLang={setLang}
          />
        }
      />
      <Route
        path="*"
        element={
          <NotFound
            language={language}
            setLang={setLang}
            nr={nr}
          />
        }
      />
    </Routes>
  </Router>
  );
};

export default AppRoutes;
