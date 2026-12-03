from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def CheckEven(request):
    n = 10

    if n % 2 == 0:
        return HttpResponse(f"{n} is Even Number")
    else:
        return HttpResponse(f"{n} is Odd Number")


def CheckOdd(request):
    n = 15

    if n % 2 != 0:
        return HttpResponse(f"{n} is Odd Number")
    else:
        return HttpResponse(f"{n} is Even Number")


def CheckNumber(request):
    n = 20

    if n % 2 == 0:
        return HttpResponse("Number is Even")
    else:
        return HttpResponse("Number is Odd")


def NumberDetails(request):
    n = 25

    if n % 2 == 0:
        result = "Even"
    else:
        result = "Odd"

    return HttpResponse(f"Number: {n} | Result: {result}")