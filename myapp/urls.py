from django.urls import path
from myapp.views import http_test, json_test,home

urlpatterns = [
    path("http-test", http_test),
    path("json-test", json_test),
    path("",home)
]
