from django.views import View
from django.shortcuts import render
from datetime import date
from django.db.models import Count, Q
from employees.models import Employee, Attendance

class DashboardView(View):

    def get(self, request):
        today = date.today()

        # KPI counts
        total_employees = Employee.objects.count()

        present_today = Attendance.objects.filter(date=today, status="Present").count()

        absent_today = Attendance.objects.filter(date=today, status="Absent").count()

        new_joinees = Employee.objects.filter(created_on__month=today.month, created_on__year=today.year).count()

        # Recently added employees
        recent_employees = Employee.objects.order_by("-created_on")[:5]

        context = {
            "total_employees": total_employees,
            "present_today": present_today,
            "absent_today": absent_today,
            "new_joinees": new_joinees,
            "recent_employees": recent_employees,
        }

        return render(request, "dashboard.html", context)
