from django.urls import path

from . import views

app_name = "uni"

urlpatterns = [
    path("", views.hamava_login_view, name="hamava_login"),
]
