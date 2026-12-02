from django.urls import path

from .views import (
    CourseCreateView,
    CourseDeleteView,
    CourseDetailView,
    CourseListView,
    CourseUpdateView,
    HamavaLoginView,
    ProfessorCoursesView,
    ProfessorCreateView,
    ProfessorDeleteView,
    ProfessorListView,
    ProfessorSelectTeachingCourseView,
    ProfessorUpdateView,
    RecordsListView,
    UserLoginView,
    UserLogoutView,
    UserPasswordResetCompleteView,
    UserPasswordResetConfirmView,
    UserPasswordResetDoneView,
    UserPasswordResetView,
)

app_name = "uni"

urlpatterns = [
    path("", HamavaLoginView.as_view(), name="hamava_login"),
    path("login/", UserLoginView.as_view(), name="login"),
    path("logout/", UserLogoutView.as_view(), name="logout"),
    path("password-reset/", UserPasswordResetView.as_view(), name="password_reset"),
    path("password-reset/done/", UserPasswordResetDoneView.as_view(), name="password_reset_done"),
    path(
        "reset/<uidb64>/<token>/",
        UserPasswordResetConfirmView.as_view(),
        name="password_reset_confirm",
    ),
    path("reset/done/", UserPasswordResetCompleteView.as_view(), name="password_reset_complete"),
    path("records/", RecordsListView.as_view(), name="records_list"),
    path("professors/", ProfessorListView.as_view(), name="professors_list"),
    path("professors/create/", ProfessorCreateView.as_view(), name="professor_create"),
    path("professors/<int:pk>/", ProfessorCoursesView.as_view(), name="professor_courses"),
    path(
        "professors/<int:pk>/select-course/",
        ProfessorSelectTeachingCourseView.as_view(),
        name="professor_select_course",
    ),
    path("professors/<int:pk>/edit/", ProfessorUpdateView.as_view(), name="professor_update"),
    path("professors/<int:pk>/delete/", ProfessorDeleteView.as_view(), name="professor_delete"),
    path("courses/", CourseListView.as_view(), name="courses_list"),
    path("courses/create/", CourseCreateView.as_view(), name="course_create"),
    path("courses/<int:pk>/", CourseDetailView.as_view(), name="course_detail"),
    path("courses/<int:pk>/edit/", CourseUpdateView.as_view(), name="course_update"),
    path("courses/<int:pk>/delete/", CourseDeleteView.as_view(), name="course_delete"),
]
