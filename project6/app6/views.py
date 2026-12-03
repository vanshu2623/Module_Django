from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def PositiveNumber(request):
    n = 10

    if n > 0:
        return HttpResponse(f"{n} is a Positive Number")
    else:
        return HttpResponse(f"{n} is Not Positive")


def NegativeNumber(request):
    n = -5

    if n < 0:
        return HttpResponse(f"{n} is a Negative Number")
    else:
        return HttpResponse(f"{n} is Not Negative")


def ZeroNumber(request):
    n = 0

    if n == 0:
        return HttpResponse("Number is Zero")
    else:
        return HttpResponse("Number is Not Zero")


def CheckNumber(request):
    n = -15

    if n > 0:
        result = "Positive"
    elif n < 0:
        result = "Negative"
    else:
        result = "Zero"

    return HttpResponse(f"Number: {n} | Result: {result}")