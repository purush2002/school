from django.shortcuts import render
from django.http import HttpResponse


def transports(request):
    #return HttpResponse("<H1>Transport page<H1>")
    return render(request,'Transports.html',{})


# Create your views here.
