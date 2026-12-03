from django.urls import path
from . import views

urlpatterns = [
    path('positive/', views.PositiveNumber),
    path('negative/', views.NegativeNumber),
    path('zero/', views.ZeroNumber),
    path('check/', views.CheckNumber),
]