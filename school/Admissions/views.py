from django.shortcuts import render
from django.http import HttpResponse
from Admissions.models import Admissions


def home(request):
    #return HttpResponse("<H1>Welcome to python<H1>")
    #return render(request,'home.html',{})
    data = Admissions.objects.all()
    res = render(request,'layout.html',{'data':data})
    return res

def login(request):
    return render(request,"login.html",{})



