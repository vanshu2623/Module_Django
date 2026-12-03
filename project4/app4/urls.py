from django.urls import path
from . import views

urlpatterns = [
    path('name/', views.ProductName),
    path('price/', views.ProductPrice),
    path('quantity/', views.ProductQuantity),
    path('details/', views.ProductDetails),
]