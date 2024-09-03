from django.urls import path
from .views import RegisterView, LoginView, TimesheetView, LeadTimesheetView,ManagerTimesheetView,EmployeeDetailView,ProjectListView, EmployeeListView, HRTimeSheetView, ModuleListView, EmployeeDetailWithProjectAndModuleView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('timesheet/', TimesheetView.as_view(), name='timesheet'),
    path('lead-timesheets/', LeadTimesheetView.as_view(), name='lead-timesheets'),
    path('lead-timesheets/<int:timesheet_id>/', LeadTimesheetView.as_view(), name='lead-timesheet-update'),
    path('manager-timesheets/', ManagerTimesheetView.as_view(), name='manager-timesheets-list'),
    path('manager-timesheets/<int:timesheet_id>/', ManagerTimesheetView.as_view(), name='manager-timesheet-detail'),
    path('employee/<int:emp_id>/', EmployeeDetailView.as_view(), name='employee-detail'),
    path('projects/', ProjectListView.as_view(), name='projects-list'),
    path('employees/', EmployeeListView.as_view(), name='employee-list'),
    path('hr-timesheets/<str:emp_id>/', HRTimeSheetView.as_view(), name='hr-timesheets'),
    path('modules/', ModuleListView.as_view(), name='module-list'),
    path('employee-details/', EmployeeDetailWithProjectAndModuleView.as_view(), name='employee-detail-with-project-and-module'),
]

