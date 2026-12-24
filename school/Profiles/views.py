from django.shortcuts import render
from django.http import HttpResponse


def profiles(request):
    #return HttpResponse("<H1>Profiles page<H1>")
    return render(request,'Profiles.html')


# Create your views here.
