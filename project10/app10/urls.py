from django.urls import path
from . import views

urlpatterns = [
    path('product/', views.ProductDetails),
    path('quantity/', views.QuantityDetails),
    path('total/', views.TotalBill),
    path('final/', views.FinalBill),
]