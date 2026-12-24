from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    #return HttpResponse("<H1>Welcome to python<H1>")
    return render(request,'home.html',{})
def login(request):
    return render(request,"login.html",{})



