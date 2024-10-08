import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import Home from "../pages/Home";
import EmployeesForm from "../pages/EmployeesForm";
import Schedule from "../pages/Schedule";
import Employees from "../pages/Employees";
import EmployeeProfile from "../pages/EmployeeProfile";
import SidebarLayout from "../pages/SidebarLayout";

import NotFound from "../pages/Notfound";
import ChatRouter from "../pages/ChatRouter";

const AppRoutes = ({ nr, language, setLang }) => {
  return (
    <Router>
      <SidebarLayout>
        <Routes>
          <Route
            path="/"
            element={<Home language={language} setLang={setLang} />}
          />
          <Route
            path="/employees/addemployees"
            element={<EmployeesForm language={language} setLang={setLang} />}
          />
          <Route
            path="/employees"
            element={
              <ChatRouter language={language} setLang={setLang}>
                {" "}
                <Employees language={language} setLang={setLang} />{" "}
              </ChatRouter>
            }
          />
          <Route
            path="/schedule"
            element={
              <ChatRouter language={language} setLang={setLang}>
                <Schedule language={language} setLang={setLang} />
              </ChatRouter>
            }
          />
          <Route
            path="/employees/employeeprofile"
            element={<EmployeeProfile language={language} setLang={setLang} />}
          />
          <Route
            path="*"
            element={<NotFound language={language} setLang={setLang} nr={nr} />}
          />
        </Routes>
      </SidebarLayout>
    </Router>
  );
};

export default AppRoutes;
