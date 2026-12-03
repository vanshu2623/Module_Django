from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def CheckVoting(request):
    age = 22

    if age >= 18:
        return HttpResponse("You are eligible to vote")
    else:
        return HttpResponse("You are not eligible to vote")


def CheckDriving(request):
    age = 16

    if age >= 18:
        return HttpResponse("You are eligible for driving")
    else:
        return HttpResponse("You are not eligible for driving")


def CheckMarriage(request):
    age = 21

    if age >= 18:
        return HttpResponse("Age condition is satisfied")
    else:
        return HttpResponse("Age condition is not satisfied")


def PersonDetails(request):
    name = "Rahul"
    age = 22

    if age >= 18:
        result = "Eligible to vote"
    else:
        result = "Not eligible to vote"

    return HttpResponse(f"Name: {name} | Age: {age} | Result: {result}")