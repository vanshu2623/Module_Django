from django.urls import path
from . import views

urlpatterns = [
    path('name/', views.StudentName),
    path('age/', views.StudentAge),
    path('college/', views.StudentCollege),
    path('details/', views.StudentDetails),
]