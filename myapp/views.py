from django.shortcuts import render
from django.http import HttpResponse


def home(request):
    return render(request,"pages/index.html")


def contact(request):
    return render(request,"pages/contact.html")

def about(request):
    return render(request,"pages/about.html")



def elements(request):
    return render(request,"pages/elements.html")