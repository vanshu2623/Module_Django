from django.urls import path
from . import views

urlpatterns = [
    path('holder/', views.AccountHolder),
    path('number/', views.AccountNumber),
    path('balance/', views.AccountBalance),
    path('details/', views.BankDetails),
]