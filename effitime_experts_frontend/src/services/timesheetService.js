import axios from 'axios';

const API_URL = 'http://localhost:8000/api/timesheet/';

const timesheetService = {
    addTimesheet: (empId, date, projectName, startTime, endTime, comments) => {
        return axios.post(API_URL, {
            emp: empId,
            date: date,
            project_name: projectName,
            start_time: startTime,
            end_time: endTime,
            comments: comments,
        }, {
            headers: {
                'Content-Type': 'application/json',
                'Accept': 'application/json'
            }
        });
    },
    getTimesheets: (empId) => {
        return axios.get(API_URL, {
            params: { emp: empId },
            headers: {
                'Accept': 'application/json'
            }
        });
    }
};


export default timesheetService;

