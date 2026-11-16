from mysite.views import http_test,json_test
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("http-test", http_test),
    path("json-test", json_test),
]
