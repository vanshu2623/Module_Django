from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def ProductName(request):
    return HttpResponse("Product Name: Laptop")

def ProductPrice(request):
    return HttpResponse("Product Price: 50000")

def ProductQuantity(request):
    return HttpResponse("Product Quantity: 10")

def ProductDetails(request):
    return HttpResponse("Product: Laptop | Price: 50000 | Quantity: 10")