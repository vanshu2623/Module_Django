from django.http import HttpResponse

def Addition(request):
    a = 20
    b = 10
    c = a + b
    return HttpResponse(f"Addition of {a} + {b} = {c}")


def Subtraction(request):
    a = 20
    b = 10
    c = a - b
    return HttpResponse(f"Subtraction of {a} - {b} = {c}")


def Multiplication(request):
    a = 20
    b = 10
    c = a * b
    return HttpResponse(f"Multiplication of {a} * {b} = {c}")


def Division(request):
    a = 20
    b = 10
    c = a / b
    return HttpResponse(f"Division of {a} / {b} = {c}")