from django.shortcuts import render, redirect
from ..models import *
from django.views import View
from django.contrib import messages

class AddEmployeeView(View):
    def get(self, request):

        report_data = Employee.objects.all()
        print(report_data)
        context =  {
            "report_data": report_data
        }

        return render(request, 'add_employee.html', context)
    

    def post(self, request):

        # DELETE ACTION
        if request.POST.get("action") == "delete":
            emp_id = request.POST.get("emp_id")
            Employee.objects.filter(id=emp_id).delete()
            messages.error(request, "Employee Record Deleted Successfully")
            return redirect("AddEmployeePage")

        emp_id = request.POST.get('emp_id')
        full_name = request.POST.get('full_name')
        email_id = request.POST.get('email_id')
        dept_name = request.POST.get('dept_name')

        if not all([emp_id, full_name, email_id, dept_name]):
            messages.error(request, "All fields are required")
            return redirect("AddEmployeePage")

        if Employee.objects.filter(employee_id=emp_id).exists():
            messages.error(request, "Employee ID already exists")
            return redirect("AddEmployeePage")

        if Employee.objects.filter(email=email_id).exists():
            messages.error(request, "Email already exists")
            return redirect("AddEmployeePage")

        # Create employee
        Employee.objects.create(employee_id = emp_id, full_name = full_name, email = email_id, department = dept_name)
        messages.success(request, "Employee added successfully")
        return redirect("AddEmployeePage")