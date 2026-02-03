from django.db import models

class Employee(models.Model):
    id = models.AutoField(primary_key=True, db_column='Id')
    employee_id = models.CharField(max_length=20, unique=True, db_column='Employee_Id')
    full_name = models.CharField(max_length=100, db_column='Full_Name')
    email = models.EmailField(unique=True, db_column='Email_Add')
    department = models.CharField(max_length=50, db_column='Department')
    created_on = models.DateTimeField(auto_now_add=True, db_column='Created_On')

    class Meta:
        db_table = 'Employee_Mt'



class Attendance(models.Model):
    STATUS_CHOICES = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
    ]

    id = models.AutoField(primary_key=True, db_column='Id')
    employee = models.ForeignKey(Employee, on_delete = models.CASCADE, related_name='attendance_records', db_column='Employee_Id', to_field='employee_id')
    date = models.DateField(db_column='Date')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, db_column='Status')
    marked_on = models.DateTimeField(auto_now_add=True, db_column='Marked_On')

    class Meta:
        db_table = 'Attendance_Mt'
        unique_together = ('employee', 'date')
