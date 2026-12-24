from django.shortcuts import render
from django.http import HttpResponse


def products(request):
   # return HttpResponse("<H1>Products page<H1>")
    return render(request,'Products.html',{})


# Create your views here.
