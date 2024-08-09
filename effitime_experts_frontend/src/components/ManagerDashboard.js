// ManagerDashboard.js
import React, { useState } from "react";
import ManagerSidebar from "./ManagerSidebar";
import ManagerHome from "./ManagerHome";
import ManagerPage from "./ManagerPage";
import ManagerAddProject from "./ManagerAddProject";
import "./ManagerDashboard.css";

const ManagerDashboard = () => {
  const [activeComponent, setActiveComponent] = useState("home");

  const renderContent = () => {
    switch (activeComponent) {
      case "home":
        return <ManagerHome />;
      case "view-timesheet":
        return <ManagerPage />;
      case "add-project":
        return <ManagerAddProject />; // Render ManagerAddProject when "Add Project" is selected
      default:
        return <ManagerHome />; // Default to ManagerHome if the activeComponent is not recognized
    }
  };

  return (
    <div className="manager-dashboard">
      <ManagerSidebar setActiveComponent={setActiveComponent} />
      <div className="manager-content">{renderContent()}</div>
    </div>
  );
};

export default ManagerDashboard;
