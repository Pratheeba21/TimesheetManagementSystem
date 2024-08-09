import React, { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import axios from "axios";
import "./EmployeeDetails.css";

axios.defaults.baseURL = "http://localhost:8000"; // Backend URL

const EmployeeDetails = () => {
  document.title = "Employee | Details";
  const [employees, setEmployees] = useState([]);
  const [filteredEmployees, setFilteredEmployees] = useState([]); // New state for filtered employees
  const [searchTerm, setSearchTerm] = useState(""); // State for search term
  const navigate = useNavigate();

  useEffect(() => {
    axios
      .get("/api/employees/")
      .then((response) => {
        setEmployees(response.data);
        setFilteredEmployees(response.data); // Initialize with all employees
      })
      .catch((error) => {
        console.error("Error fetching employees:", error);
      });
  }, []);

  // Filter employees based on search term
  useEffect(() => {
    setFilteredEmployees(
      employees.filter((employee) =>
        employee.emp_id.toLowerCase().includes(searchTerm.toLowerCase())
      )
    );
  }, [searchTerm, employees]);

  const handleEmployeeClick = (empId) => {
    navigate(`/employee-details/${empId}`);
  };

  return (
    <div className="employee-details-container">
      <h2>Employee Details</h2>
      <input
        type="text"
        placeholder="Search by Employee ID"
        value={searchTerm}
        onChange={(e) => setSearchTerm(e.target.value)}
        className="search-bar"
      />
      <table>
        <thead>
          <tr>
            <th>Sl.no</th>
            <th>Employee ID</th>
          </tr>
        </thead>
        <tbody>
          {filteredEmployees.map((employee, index) => (
            <tr key={employee.emp_id}>
              <td>{index + 1}</td>
              <td
                onClick={() => handleEmployeeClick(employee.emp_id)}
                className="clickable-emp-id"
              >
                {employee.emp_id}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default EmployeeDetails;
