
from django.http import HttpResponse, JsonResponse


def http_test(request):
    return HttpResponse("hello")


def json_test(request):
    return JsonResponse({"name": "ali"})


def home(request):
    return HttpResponse("home page !")
