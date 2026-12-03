from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def AccountHolder(request):
    name = "Rahul"
    return HttpResponse(f"Account Holder Name: {name}")


def AccountNumber(request):
    acc_no = 1234567890
    return HttpResponse(f"Account Number: {acc_no}")


def AccountBalance(request):
    balance = 25000
    return HttpResponse(f"Account Balance: Rs. {balance}")


def BankDetails(request):
    name = "Rahul"
    acc_no = 1234567890
    balance = 25000
    bank = "State Bank of India"

    return HttpResponse(
        f"Bank: {bank} | Name: {name} | "
        f"Account Number: {acc_no} | Balance: Rs. {balance}"
    )