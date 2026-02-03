from django.shortcuts import render, redirect
from django.views import View
from django.contrib import messages
from datetime import date
from ..models import *

class AttendanceView(View):
    def get(self, request):
        filter_date = request.GET.get('filter_date')
        current_date = date.today()

        dropdown_employees = Employee.objects.values('employee_id', 'full_name')
        attendance_data = Attendance.objects.all()

        if filter_date:
            attendance_data = Attendance.objects.filter(date = filter_date)

        context = {
            "dropdown_employees": dropdown_employees,
            "attendance_data": attendance_data,
            'current_date' : current_date
        }

        return render(request, 'attendance.html', context)
    
    def post(self, request):

        emp_id = request.POST.get("employee")
        date = request.POST.get("date")
        status = request.POST.get("status")

        if not emp_id or not date or not status:
            messages.error(request, "All fields are required")
            return redirect("AttendancePage")

        # Check duplicate attendance
        is_exists = Attendance.objects.filter(employee_id=emp_id, date=date).exists()

        if is_exists:
            messages.warning(request, "Attendance for this employee on the selected date already exists")
            return redirect("AttendancePage")

        Attendance.objects.create(employee_id=emp_id, date=date, status=status)

        messages.success(request, "Attendance marked successfully")
        return redirect("AttendancePage")
