from django.shortcuts import render
from django.http import HttpResponse


def services(request):
   # return HttpResponse("<H1>Services<H1>")
   return render(request,'Services.html',{})



# Create your views here.
