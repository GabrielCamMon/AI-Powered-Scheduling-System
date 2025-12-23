import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import Home from "../pages/Home";
import EmployeesForm from "../pages/EmployeesForm";
import Schedule from "../pages/Schedule";
import Employees from "../pages/Employees";
import EmployeeProfile from "../pages/EmployeeProfile";
import SidebarLayout from "../components/SidebarLayout";
import { useEffect } from "react";

import { sessionState, useChatSession } from "@chainlit/react-client";
import { useRecoilValue } from "recoil";
import NotFound from "../pages/Notfound";

import ChatRouter from "./ChatRouter";
const CHAINLIT_SERVER = "http://localhost:8000/chainlit-tool"
const userEnv = {
  /* user environment variables */
};
const AppRoutes = ({ language, setLang }) => {
  const { connect } = useChatSession();
  useEffect(() => {
    connect({ userEnv, });
  }, [connect]);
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
            element={<NotFound language={language} setLang={setLang} />}
          />
        </Routes>
      </SidebarLayout>
    </Router>
  );
};

export default AppRoutes;
