from django.shortcuts import render

def test(request):
    context={'name':"ali"}
    return render(request,"pages/test.html",context)