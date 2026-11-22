from django.shortcuts import render
from django.http import HttpResponse


def home_page_view(request):
    return render(request,"index.html")


def contact(request):
    return render(request,"pages/contact.html")

def about(request):
    return render(request,"pages/about.html")