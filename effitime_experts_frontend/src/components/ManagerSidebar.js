// ManagerSidebar.js
import React from "react";
import {
  FaHome,
  FaListAlt,
  FaSignOutAlt,
  FaProjectDiagram,
} from "react-icons/fa"; // Import FaProjectDiagram for the Add Project icon
import "./ManagerSidebar.css";

const ManagerSidebar = ({ setActiveComponent }) => {
  return (
    <div className="manager-sidebar">
      <h2>Manager Dashboard</h2>
      <ul>
        <li onClick={() => setActiveComponent("home")}>
          <FaHome className="icon" /> Dashboard
        </li>
        <li onClick={() => setActiveComponent("view-timesheet")}>
          <FaListAlt className="icon" /> View Timesheet
        </li>
        <li onClick={() => setActiveComponent("add-project")}>
          <FaProjectDiagram className="icon" /> Add Project{" "}
          {/* Add Project option */}
        </li>
        <li
          onClick={() => {
            localStorage.removeItem("token");
            localStorage.removeItem("empId");
            window.location.href = "/login";
          }}
        >
          <FaSignOutAlt className="icon" /> Logout
        </li>
      </ul>
    </div>
  );
};

export default ManagerSidebar;
