from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

def homepage(request):
    return render(request, 'home.html')


def aboutpage(request):
    return render(request, 'about.html')


def coursespage(request):

    courses = [
        'Computer Science Engineering',
        'Mechanical Engineering',
        'Civil Engineering',
        'Electrical Engineering',
        'Information Technology'
    ]

    return render(request, 'courses.html', {'courses': courses})


def facultypage(request):

    faculty = [
        {'name': 'Rahul Sharma', 'subject': 'Python'},
        {'name': 'Priya Patil', 'subject': 'Database'},
        {'name': 'Amit Verma', 'subject': 'Java'},
        {'name': 'Sneha Joshi', 'subject': 'Mathematics'}
    ]

    return render(request, 'faculty.html', {'faculty': faculty})


def contactpage(request):
    return render(request, 'contact.html')