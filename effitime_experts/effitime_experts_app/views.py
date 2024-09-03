from rest_framework import status , generics
from rest_framework.response import Response
from rest_framework.views import APIView
from django.views import View
from django.http import JsonResponse
from django.shortcuts import get_object_or_404 ,render
from django.contrib.auth.hashers import make_password, check_password
from .models import Employee, Timesheet, Project, Module
from .serializers import EmployeeSerializer, TimesheetSerializer, ProjectSerializer, EmployeeListSerializer, ModuleSerializer, EmployeeDetailWithProjectAndModuleSerializer

class RegisterView(APIView):
    def post(self, request):
        employees = request.data
        
        # Check if the input is a list of employees
        if not isinstance(employees, list):
            return Response({"error": "Expected a list of employees"}, status=status.HTTP_400_BAD_REQUEST)

        responses = []

        for data in employees:
            # Check if passwords match
            if data.get('password') != data.get('confirm_password'):
                responses.append({"emp_id": data.get('emp_id'), "error": "Passwords do not match"})
                continue

            # Hash the password
            data['password'] = make_password(data['password'])

            # Serialize the data
            serializer = EmployeeSerializer(data=data)

            # Check if the data is valid
            if serializer.is_valid():
                serializer.save()
                responses.append({"emp_id": data.get('emp_id'), "status": "success"})
            else:
                responses.append({"emp_id": data.get('emp_id'), "errors": serializer.errors})

        # Return a multi-status response
        return Response(responses, status=status.HTTP_207_MULTI_STATUS)


# class RegisterView1(APIView):
#     def post(self, request):
#         data = request.data
        
#         if not isinstance(data, list):
#             return Response({"error": "Data must be a list of employee records"}, status=status.HTTP_400_BAD_REQUEST)
        
#         responses = []
#         for record in data:
#             if record.get('password') != record.get('confirm_password'):
#                 responses.append({"error": "Passwords do not match for employee with emp_id: " + record.get('emp_id')})
#                 continue

#             record['password'] = make_password(record['password'])
#             serializer = EmployeeSerializer(data=record)

#             if serializer.is_valid():
#                 serializer.save()
#                 responses.append({"emp_id": record.get('emp_id'), "status": "Registered"})
#             else:
#                 responses.append({"emp_id": record.get('emp_id'), "errors": serializer.errors})

#         return Response(responses, status=status.HTTP_200_OK)


class LoginView(APIView):
    def post(self, request):
        data = request.data

        emp_id = data.get('emp_id')
        password = data.get('password')
        try:
            employee = Employee.objects.get(emp_id=emp_id)
            if check_password(password, employee.password):
                return Response({
                    "message": "Login successful",
                    "emp_id": employee.emp_id,
                    "emp_name": employee.emp_name,
                    "joining_date": employee.joining_date,
                    "person_status": employee.person_status
                }, status=status.HTTP_200_OK)
            else:
                return Response({"error": "Invalid password"}, status=status.HTTP_400_BAD_REQUEST)
        except Employee.DoesNotExist:
            return Response({"error": "Employee not found"}, status=status.HTTP_404_NOT_FOUND)

class EmployeeDetailView(View):
    def get(self, request, emp_id):
        try:
            employee = Employee.objects.get(emp_id=emp_id)
            employee_data = {
                'emp_id': employee.emp_id,
                'emp_name': employee.emp_name,
                'joining_date': employee.joining_date,
            }
            return JsonResponse(employee_data)
        except Employee.DoesNotExist:
            return JsonResponse({'error': 'Employee not found'}, status=404)

class TimesheetView(APIView):
    def get(self, request):
        emp_id = request.query_params.get('emp')
        if emp_id:
            timesheets = Timesheet.objects.filter(emp_id=emp_id)
        else:
            timesheets = Timesheet.objects.all()
        serializer = TimesheetSerializer(timesheets, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        data = request.data
        total_hours = calculate_total_hours(data['start_time'], data['end_time'])
        data['total_hours'] = total_hours

        serializer = TimesheetSerializer(data=data)
        if serializer.is_valid():
            timesheet = serializer.save()
            response_data = TimesheetSerializer(timesheet).data
            response_data['total_hours'] = total_hours
            return Response(response_data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ViewTimesheetView(APIView):
    def get(self, request):
        timesheets = Timesheet.objects.all()
        serializer = TimesheetSerializer(timesheets, many=True)
        if request.content_type == 'application/json':
            return JsonResponse(serializer.data, safe=False)
        else:
            return render(request, 'view_timesheet.html', {'timesheets': serializer.data})


def calculate_total_hours(start_time, end_time):
    from datetime import datetime
    fmt = '%H:%M'
    start = datetime.strptime(start_time, fmt)
    end = datetime.strptime(end_time, fmt)
    total_hours = (end - start).seconds / 3600
    return round(total_hours, 2)


class LeadTimesheetView(APIView):
    def get(self, request):
        timesheets = Timesheet.objects.select_related('emp').all()
        serializer = TimesheetSerializer(timesheets, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, timesheet_id):
        timesheet = get_object_or_404(Timesheet, id=timesheet_id)
        data = request.data
        timesheet.lead_approval = data.get('lead_approval', timesheet.lead_approval)
        timesheet.save()
        serializer = TimesheetSerializer(timesheet)
        return Response(serializer.data, status=status.HTTP_200_OK)

class ManagerTimesheetView(APIView):
    def get(self, request):
        timesheets = Timesheet.objects.select_related('emp').all()
        serializer = TimesheetSerializer(timesheets, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def put(self, request, timesheet_id):
        timesheet = get_object_or_404(Timesheet, id=timesheet_id)
        data = request.data
        timesheet.manager_approval = data.get('manager_approval', timesheet.manager_approval)
        timesheet.save()
        serializer = TimesheetSerializer(timesheet)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ProjectListView(APIView):
    def get(self, request):
        projects = Project.objects.all()
        serializer = ProjectSerializer(projects, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        data = request.data
        serializer = ProjectSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'emp_id': serializer.data['emp_id'],
                'project_name': serializer.data['project_name']
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class EmployeeListView(APIView):
    def get(self, request, *args, **kwargs):
        # Filter employees by person_status (only those with the status "employee")
        employees = Employee.objects.filter(person_status='Employee')
        serializer = EmployeeListSerializer(employees, many=True)
        return Response(serializer.data)



class HRTimeSheetView(APIView):
    def get(self, request, emp_id):
        timesheets = Timesheet.objects.filter(emp_id=emp_id)
        serializer = TimesheetSerializer(timesheets, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    



# class ModuleListView(generics.ListCreateAPIView):
#     queryset = Module.objects.all()
#     serializer_class = ModuleSerializer

class ModuleListView(APIView):
    def get(self, request):
        modules = Module.objects.all()
        serializer = ModuleSerializer(modules, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        data = request.data
        serializer = ModuleSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                'employee_id': serializer.data['emp_id'],
                'employee_name': serializer.data['emp_name'],
                'module_name': serializer.data['module_name'],
            }, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class EmployeeDetailWithProjectAndModuleView(generics.ListAPIView):
    serializer_class = EmployeeDetailWithProjectAndModuleSerializer

    def get_queryset(self):
        return Employee.objects.all()