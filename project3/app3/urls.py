from django.urls import path
from . import views

urlpatterns = [
    path('name/', views.EmployeeName),
    path('id/', views.EmployeeId),
    path('department/', views.EmployeeDepartment),
    path('details/', views.EmployeeDetails),
]