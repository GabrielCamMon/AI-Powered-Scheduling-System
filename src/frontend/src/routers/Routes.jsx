import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import Home from "../pages/Home";
import EmployeesForm from "../pages/EmployeesForm";
import Schedule from "../pages/Schedule";
import Employees from "../pages/Employees";
import EmployeeProfile from "../pages/EmployeeProfile";

import NotFound from "../pages/Notfound";

const AppRoutes = () => (
  <Router>
    <Routes>
      <Route path="/" element={<Home />} />
      <Route path="/addemployees" element={<EmployeesForm />} />
      <Route path="/employees" element={<Employees />} />
      <Route path="/schedule" element={<Schedule />} />
      <Route path="/employeeprofile" element={<EmployeeProfile />} />
      <Route path="*" element={<NotFound />} />
    </Routes>
  </Router>
);

export default AppRoutes;
