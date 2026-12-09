from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomePage, name='home'),

    path('addstudent/', views.GetAddStudentPage, name='addstudent'),

    path('students/', views.StudentListPage, name='student_list'),

    path('delete/<int:id>/', views.DeleteStudent, name='delete_student'),
]