from django.urls import path
from . import views

urlpatterns = [
    path('units/', views.ElectricityUnits),
    path('rate/', views.ElectricityRate),
    path('bill/', views.ElectricityBill),
    path('details/', views.ConsumerDetails),
]