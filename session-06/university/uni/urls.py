from django.urls import path

from .views import (
    CourseCreateView,
    CourseDetailView,
    CourseListView,
    HamavaLoginView,
    ProfessorCoursesView,
    ProfessorCreateView,
    ProfessorListView,
    RecordsListView,
)

app_name = "uni"

urlpatterns = [
    path("", HamavaLoginView.as_view(), name="hamava_login"),
    path("records/", RecordsListView.as_view(), name="records_list"),
    path("professors/", ProfessorListView.as_view(), name="professors_list"),
    path("professors/create/", ProfessorCreateView.as_view(), name="professor_create"),
    path("professors/<int:pk>/", ProfessorCoursesView.as_view(), name="professor_courses"),
    path("courses/", CourseListView.as_view(), name="courses_list"),
    path("courses/create/", CourseCreateView.as_view(), name="course_create"),
    path("courses/<int:pk>/", CourseDetailView.as_view(), name="course_detail"),
]
