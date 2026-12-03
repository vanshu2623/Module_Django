from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def ProductDetails(request):
    product = "Shirt"
    price = 800
    return HttpResponse(f"Product: {product} | Price: Rs. {price}")


def QuantityDetails(request):
    quantity = 3
    return HttpResponse(f"Quantity: {quantity}")


def TotalBill(request):
    price = 800
    quantity = 3
    total = price * quantity

    return HttpResponse(f"Total Bill: Rs. {total}")


def FinalBill(request):
    product = "Shirt"
    price = 800
    quantity = 3
    total = price * quantity
    discount = 10
    discount_amount = total * discount / 100
    final_amount = total - discount_amount

    return HttpResponse(
        f"Product: {product} | "
        f"Quantity: {quantity} | "
        f"Total: Rs. {total} | "
        f"Discount: Rs. {discount_amount} | "
        f"Final Amount: Rs. {final_amount}"
    )