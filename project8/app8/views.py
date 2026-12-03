from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def ElectricityUnits(request):
    units = 100
    return HttpResponse(f"Electricity Units: {units}")


def ElectricityRate(request):
    rate = 5
    return HttpResponse(f"Rate Per Unit: Rs. {rate}")


def ElectricityBill(request):
    units = 100
    rate = 5
    bill = units * rate

    return HttpResponse(f"Total Electricity Bill: Rs. {bill}")


def ConsumerDetails(request):
    name = "Rahul"
    units = 150
    rate = 5
    bill = units * rate

    return HttpResponse(
        f"Consumer Name: {name} | Units: {units} | "
        f"Rate: Rs. {rate} | Total Bill: Rs. {bill}"
    )