from django.shortcuts import render

# Create your views here.
from django.shortcuts import render


def homepage(request):
    return render(request, 'home.html')


def aboutpage(request):
    return render(request, 'about.html')


def employeedetails(request):

    employees = [
        {
            'id': 101,
            'name': 'Rahul Sharma',
            'department': 'IT',
            'salary': 30000,
            'email': 'rahul@gmail.com'
        },
        {
            'id': 102,
            'name': 'Priya Patil',
            'department': 'HR',
            'salary': 35000,
            'email': 'priya@gmail.com'
        },
        {
            'id': 103,
            'name': 'Amit Verma',
            'department': 'Finance',
            'salary': 40000,
            'email': 'amit@gmail.com'
        },
        {
            'id': 104,
            'name': 'Sneha Joshi',
            'department': 'Marketing',
            'salary': 32000,
            'email': 'sneha@gmail.com'
        }
    ]

    return render(request, 'employees.html',
                  {'employees': employees})


def contactpage(request):
    return render(request, 'contact.html')