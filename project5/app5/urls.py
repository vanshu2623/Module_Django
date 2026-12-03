from django.urls import path
from . import views

urlpatterns = [
    path('even/', views.CheckEven),
    path('odd/', views.CheckOdd),
    path('check/', views.CheckNumber),
    path('details/', views.NumberDetails),
]