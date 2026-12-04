from django.urls import path
from myapp.views import home, contact,about,elements

app_name="myapp"

urlpatterns = [
    path("",home,name="home"),
    path("about/",about,name="about"),
    path("contact/",contact,name="contact"),
    path("elements/",elements,name='elements')
]
