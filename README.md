# HRMS Lite

HRMS Lite is a simple web-based Human Resource Management System built using Django.  
It allows an admin to manage employee records and track daily attendance using a clean and professional interface.

The project focuses on core functionality and stability rather than advanced features.

---

## Features Implemented

### Employee Management
- Add employees with:
  - Unique Employee ID
  - Full Name
  - Email Address
  - Department
- View all employees
- Delete an employee
- Prevent duplicate employee records
- Validate required fields and email format

### Attendance Management
- Mark daily attendance for employees
- Attendance includes:
  - Date
  - Status (Present / Absent)
- Only one attendance record per employee per day
- View attendance records
- Filter attendance by date

---

## Backend & Database
- Built using Django (server-rendered views)
- Data stored in a SQL database
- Server-side validation and error handling
- User-friendly success and error messages

---

## Dashboard
Displays:
- Total employees
- Present employees (today)
- Absent employees (today)
- New joinees (current month)

---

## Assumptions
- Single admin user (no login system)
- Leave management and payroll are out of scope
- Attendance records are not editable after submission

---

## Deployment
- Application is deployment-ready
- Can be deployed as a single Django application
- Public URL and source code will be shared

---

## Note
Backend logic and frontend are connected using Django views and templates, suitable for small internal applications.

---

## Conclusion
This project demonstrates full-stack development skills using Django, including frontend UI, backend logic, database design, and validations, while keeping the system simple and usable.
