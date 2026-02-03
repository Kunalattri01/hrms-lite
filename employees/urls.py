from django.urls import path
from .views import *

urlpatterns = [
    path('add_employee/', AddEmployeeView.as_view(), name='AddEmployeePage'),
    path('attandance/', AttendanceView.as_view(), name='AttendancePage'),
]
