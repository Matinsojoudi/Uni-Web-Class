from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, render

from .models import Course, Professor


def hamava_login_view(request: HttpRequest) -> HttpResponse:
    """Render the Urmia University Hamava portal home/login page."""
    return render(request, "uni/hamava_login.html")


def professors_list_view(request: HttpRequest) -> HttpResponse:
    """Display all professors with links to their courses."""
    professors = Professor.objects.prefetch_related("courses").order_by("last_name", "first_name")
    return render(request, "uni/professors_list.html", {"professors": professors})


def professor_courses_view(request: HttpRequest, pk: int) -> HttpResponse:
    """Display courses taught by a specific professor."""
    professor = get_object_or_404(Professor.objects.prefetch_related("courses"), pk=pk)
    courses = professor.courses.order_by("code")
    return render(
        request,
        "uni/professor_courses.html",
        {"professor": professor, "courses": courses},
    )


def course_detail_view(request: HttpRequest, pk: int) -> HttpResponse:
    """Display full details for a single course."""
    course = get_object_or_404(Course.objects.select_related("professor"), pk=pk)
    return render(request, "uni/course_detail.html", {"course": course})
