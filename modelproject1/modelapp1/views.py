from django.shortcuts import render, redirect
from .models import Student

# Home Page
def HomePage(request):
    return render(request, 'home.html')


# Add Student
def GetAddStudentPage(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        mobile = request.POST.get('mobile')
        city = request.POST.get('city')
        course = request.POST.get('course')

        Student.objects.create(
            name=name,
            email=email,
            mobile=mobile,
            city=city,
            course=course
        )

        return redirect('student_list')

    return render(request, 'addstudent.html')


# Student List
def StudentListPage(request):
    students = Student.objects.all()

    return render(
        request,
        'student_list.html',
        {'students': students}
    )


# Delete Student
def DeleteStudent(request, id):
    if request.method == 'POST':
        student = Student.objects.get(id=id)
        student.delete()

    return redirect('student_list')