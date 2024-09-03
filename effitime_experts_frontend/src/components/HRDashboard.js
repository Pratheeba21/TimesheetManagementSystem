import React, { useState, useEffect } from "react";
import HRSidebar from "./HRSidebar"; // Sidebar with updated menu
import HRHome from "./HRHome"; // HR-specific Home component
import EmployeeDetails from "./EmployeeDetails"; // Employee Details component
import EmployeeInfo from "./EmployeeInfo"; // Employee Info component
import EmployeeTimesheetDetails from "./EmployeeTimesheetDetails"; // Employee Timesheet component
import "./HRDashboard.css"; // HR dashboard styling

const HRDashboard = () => {
  document.title = "Dashboard | HR"; // Set the document title

  // Retrieve the active component from localStorage, default to "home"
  const [activeComponent, setActiveComponent] = useState(() => {
    return localStorage.getItem("hrActiveComponent") || "home";
  });

  // Save the active component to localStorage whenever it changes
  useEffect(() => {
    localStorage.setItem("hrActiveComponent", activeComponent);
  }, [activeComponent]);

  const renderContent = () => {
    switch (activeComponent) {
      case "home":
        return <HRHome />; // HR-specific Home component
      case "employee-details":
        return <EmployeeDetails />; // Employee Details component
      case "employee-info":
        return <EmployeeInfo />; // Employee Info component
      case "employee-timesheet-details":
        return <EmployeeTimesheetDetails />; // Employee Timesheet component
      default:
        return <HRHome />; // Default fallback
    }
  };

  return (
    <div className="hr-dashboard">
      <HRSidebar setActiveComponent={setActiveComponent} />
      <div className="hr-content">{renderContent()}</div>
    </div>
  );
};

export default HRDashboard;
