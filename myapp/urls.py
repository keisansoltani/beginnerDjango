from django.urls import path
from myapp.views import home_page_view, contact,about

urlpatterns = [
    path("",home_page_view),
    path("about/",about),
    path("contact/",contact)
]
