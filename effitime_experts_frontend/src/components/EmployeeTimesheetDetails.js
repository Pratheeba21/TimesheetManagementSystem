import React, { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import axios from "axios"; // or your preferred HTTP library
import "./EmployeeTimesheetDetails.css"; // Make sure to create this file for styling

const EmployeeTimesheetDetails = () => {
  const { empId } = useParams();
  const [timesheets, setTimesheets] = useState([]);

  useEffect(() => {
    const fetchTimesheets = async () => {
      try {
        const response = await axios.get(`/api/hr-timesheets/${empId}`); // Updated endpoint
        setTimesheets(response.data);
      } catch (error) {
        console.error("Error fetching timesheets:", error);
      }
    };

    fetchTimesheets();
  }, [empId]);

  return (
    <div className="timesheet-details-container">
      <h2>Timesheet Details for Employee {empId}</h2>
      <table>
        <thead>
          <tr>
            <th>Date</th>
            <th>Start Time</th>
            <th>End Time</th>
            <th>Total Hours</th>
          </tr>
        </thead>
        <tbody>
          {timesheets.map((timesheet) => (
            <tr key={timesheet.id}>
              <td>{timesheet.date}</td>
              <td>{timesheet.start_time}</td>
              <td>{timesheet.end_time}</td>
              <td>{timesheet.total_hours}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default EmployeeTimesheetDetails;
