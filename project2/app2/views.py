from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def StudentName(request):
    return HttpResponse("Student Name: Vanshika")

def StudentAge(request):
    return HttpResponse("Student Age: 22")

def StudentCollege(request):
    return HttpResponse("College: Tulsiramji Gaikwad Patil College")

def StudentDetails(request):
    return HttpResponse("Name: Vanshika | Age: 22 | Course: B.Tech CSE")