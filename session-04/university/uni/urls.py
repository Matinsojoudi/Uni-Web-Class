from django.urls import path

from . import views

app_name = "uni"

urlpatterns = [
    path("", views.hamava_login_view, name="hamava_login"),
    path("records/", views.records_list_view, name="records_list"),
    path("professors/", views.professors_list_view, name="professors_list"),
    path("professors/<int:pk>/", views.professor_courses_view, name="professor_courses"),
    path("courses/<int:pk>/", views.course_detail_view, name="course_detail"),
]
