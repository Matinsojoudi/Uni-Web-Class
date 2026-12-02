from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, render

from .models import Course, Professor


def hamava_login_view(request: HttpRequest) -> HttpResponse:
    """Render the Urmia University Hamava portal home/login page (Bootstrap-only)."""
    return render(request, "uni/hamava_login.html")


def records_list_view(request: HttpRequest) -> HttpResponse:
    """Display all Professor and Course records in striped Bootstrap tables."""
    professors = Professor.objects.prefetch_related("courses").order_by("professor_code")
    courses = Course.objects.select_related("professor").order_by("code")
    return render(
        request,
        "uni/records_list.html",
        {"professors": professors, "courses": courses},
    )


def professors_list_view(request: HttpRequest) -> HttpResponse:
    """Display all professors in a striped Bootstrap table."""
    professors = Professor.objects.prefetch_related("courses").order_by("last_name", "first_name")
    return render(request, "uni/professors_list.html", {"professors": professors})


def professor_courses_view(request: HttpRequest, pk: int) -> HttpResponse:
    """Display courses taught by a specific professor in a striped Bootstrap table."""
    professor = get_object_or_404(Professor.objects.prefetch_related("courses"), pk=pk)
    courses = professor.courses.order_by("code")
    return render(
        request,
        "uni/professor_courses.html",
        {"professor": professor, "courses": courses},
    )


def course_detail_view(request: HttpRequest, pk: int) -> HttpResponse:
    """Display full details for a single course using Bootstrap."""
    course = get_object_or_404(Course.objects.select_related("professor"), pk=pk)
    return render(request, "uni/course_detail.html", {"course": course})
