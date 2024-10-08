import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import Home from "../pages/Home";
import EmployeesForm from "../pages/EmployeesForm";
import Schedule from "../pages/Schedule";
import Employees from "../pages/Employees";
import EmployeeProfile from "../pages/EmployeeProfile";
import SidebarLayout from "../pages/SidebarLayout";

import NotFound from "../pages/Notfound";

const AppRoutes = () => (
  <Router>
    <SidebarLayout>
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/employees" element={<Employees />} />
        <Route path="/employees/addemployees" element={<EmployeesForm />} />
        <Route
          path="/employees/employeeprofile"
          element={<EmployeeProfile />}
        />
        <Route path="/schedule" element={<Schedule />} />
        <Route path="*" element={<NotFound />} />
      </Routes>
    </SidebarLayout>
  </Router>
);

export default AppRoutes;
