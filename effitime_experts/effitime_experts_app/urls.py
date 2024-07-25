from django.urls import path
from .views import RegisterView, LoginView, TimesheetView

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('timesheet/', TimesheetView.as_view(), name='timesheet'),
    # Add other URLs here
]
