from django.urls import path
from . import views

urlpatterns = [
    path('addition/', views.Addition),
    path('subtraction/', views.Subtraction),
    path('multiplication/', views.Multiplication),
    path('division/', views.Division),
]