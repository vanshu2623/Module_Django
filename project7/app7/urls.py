from django.urls import path
from . import views

urlpatterns = [
    path('voting/', views.CheckVoting),
    path('driving/', views.CheckDriving),
    path('marriage/', views.CheckMarriage),
    path('details/', views.PersonDetails),
]