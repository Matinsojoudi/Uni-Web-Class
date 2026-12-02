from django.urls import path

from . import views

app_name = "computer"

urlpatterns = [
    path("Student/", views.student_view, name="student"),
    path("Profesor/", views.profesor_view, name="profesor"),
    path("Accountant/", views.accountant_view, name="accountant"),
]
