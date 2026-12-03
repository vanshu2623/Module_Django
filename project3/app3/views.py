from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def EmployeeName(request):
    return HttpResponse("Employee Name: Rahul")

def EmployeeId(request):
    return HttpResponse("Employee ID: 101")

def EmployeeDepartment(request):
    return HttpResponse("Department: Python Development")

def EmployeeDetails(request):
    return HttpResponse(
        "Name: Rahul | ID: 101 | Department: Python Development | Salary: 30000"
    )