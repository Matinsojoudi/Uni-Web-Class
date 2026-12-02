import json
from typing import Any

from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import (
    LoginView,
    LogoutView,
    PasswordResetCompleteView,
    PasswordResetConfirmView,
    PasswordResetDoneView,
    PasswordResetView,
)
from django.db.models import QuerySet
from django.http import HttpRequest, HttpResponse
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse, reverse_lazy
from django.utils import timezone
from django.views import View
from django.views.generic import CreateView, DeleteView, DetailView, ListView, TemplateView, UpdateView

from .forms import CourseForm, ProfessorForm
from .models import Course, Professor


class VisitSessionMixin:
    """Track visit count and last visit timestamp in Django session."""

    def dispatch(self, request: HttpRequest, *args: Any, **kwargs: Any) -> HttpResponse:
        self.previous_visit = request.session.get("last_visit")
        visit_count = request.session.get("visit_count", 0) + 1
        current_time = timezone.localtime().strftime("%Y-%m-%d %H:%M:%S")
        request.session["visit_count"] = visit_count
        request.session["last_visit"] = current_time
        self.current_visit_count = visit_count
        self.current_visit_time = current_time
        return super().dispatch(request, *args, **kwargs)  # type: ignore[misc]

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)  # type: ignore[misc]
        context["visit_count"] = getattr(self, "current_visit_count", 1)
        context["last_visit"] = getattr(self, "previous_visit", None) or getattr(
            self, "current_visit_time", ""
        )
        return context


class UserLoginView(VisitSessionMixin, LoginView):
    """Class-based login view for authenticated CRUD actions."""

    template_name = "uni/login.html"


class UserLogoutView(LogoutView):
    """Class-based logout view."""

    next_page = reverse_lazy("uni:hamava_login")


class UserPasswordResetView(VisitSessionMixin, PasswordResetView):
    """Send password reset email."""

    template_name = "uni/password_reset_form.html"
    email_template_name = "uni/password_reset_email.html"
    subject_template_name = "uni/password_reset_subject.txt"
    success_url = reverse_lazy("uni:password_reset_done")


class UserPasswordResetDoneView(VisitSessionMixin, PasswordResetDoneView):
    """Confirm password reset email has been sent."""

    template_name = "uni/password_reset_done.html"


class UserPasswordResetConfirmView(VisitSessionMixin, PasswordResetConfirmView):
    """Allow user to set a new password from email link."""

    template_name = "uni/password_reset_confirm.html"
    success_url = reverse_lazy("uni:password_reset_complete")


class UserPasswordResetCompleteView(VisitSessionMixin, PasswordResetCompleteView):
    """Confirm password has been reset."""

    template_name = "uni/password_reset_complete.html"


class HamavaLoginView(VisitSessionMixin, TemplateView):
    """Render the Urmia University Hamava portal home/login page."""

    template_name = "uni/hamava_login.html"


class RecordsListView(VisitSessionMixin, TemplateView):
    """Display all Professor and Course records in striped Bootstrap tables."""

    template_name = "uni/records_list.html"

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["professors"] = Professor.objects.prefetch_related("courses").order_by("professor_code")
        context["courses"] = Course.objects.select_related("professor").order_by("code")
        return context


class ProfessorListView(VisitSessionMixin, ListView):
    """Display all professors using Django's generic ListView."""

    model = Professor
    template_name = "uni/professors_list.html"
    context_object_name = "professors"
    ordering = ["last_name", "first_name"]

    def get_queryset(self) -> QuerySet[Professor]:
        return super().get_queryset().prefetch_related("courses")


class ProfessorCreateView(VisitSessionMixin, CreateView):
    """Create a new Professor record."""

    model = Professor
    form_class = ProfessorForm
    template_name = "uni/professor_form.html"
    success_url = reverse_lazy("uni:professors_list")


class ProfessorUpdateView(VisitSessionMixin, LoginRequiredMixin, UpdateView):
    """Update an existing Professor record (authenticated users only)."""

    model = Professor
    form_class = ProfessorForm
    template_name = "uni/professor_form.html"
    success_url = reverse_lazy("uni:professors_list")


class ProfessorDeleteView(VisitSessionMixin, LoginRequiredMixin, DeleteView):
    """Delete an existing Professor record (authenticated users only)."""

    model = Professor
    template_name = "uni/professor_confirm_delete.html"
    context_object_name = "professor"
    success_url = reverse_lazy("uni:professors_list")


def _parse_teaching_cookie(raw_value: str | None) -> list[int]:
    if not raw_value:
        return []
    try:
        data = json.loads(raw_value)
        if isinstance(data, list):
            return [int(item) for item in data]
    except (ValueError, TypeError):
        pass
    return []


class ProfessorCoursesView(VisitSessionMixin, ListView):
    """Display courses taught by a specific professor and selected teaching courses from cookie."""

    model = Course
    template_name = "uni/professor_courses.html"
    context_object_name = "courses"

    def get_queryset(self) -> QuerySet[Course]:
        self.professor = get_object_or_404(Professor, pk=self.kwargs["pk"])
        return Course.objects.filter(professor=self.professor).order_by("code")

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["professor"] = self.professor
        cookie_name = f"teaching_courses_{self.professor.pk}"
        selected_ids = _parse_teaching_cookie(self.request.COOKIES.get(cookie_name))
        context["selected_course_ids"] = selected_ids
        context["selected_courses"] = Course.objects.filter(
            professor=self.professor,
            pk__in=selected_ids,
        ).order_by("code")
        return context


class ProfessorSelectTeachingCourseView(View):
    """Save or remove a professor's selected teaching course in an HTTP cookie."""

    def post(self, request: HttpRequest, pk: int) -> HttpResponse:
        professor = get_object_or_404(Professor, pk=pk)
        course_id_raw = request.POST.get("course_id")
        action = request.POST.get("action", "add")
        cookie_name = f"teaching_courses_{professor.pk}"
        selected_ids = _parse_teaching_cookie(request.COOKIES.get(cookie_name))

        if course_id_raw and course_id_raw.isdigit():
            course = get_object_or_404(Course, pk=int(course_id_raw), professor=professor)
            if action == "remove":
                selected_ids = [cid for cid in selected_ids if cid != course.pk]
            elif course.pk not in selected_ids:
                selected_ids.append(course.pk)

        response = redirect(reverse("uni:professor_courses", args=[professor.pk]))
        response.set_cookie(cookie_name, json.dumps(selected_ids), max_age=60 * 60 * 24 * 30)
        return response


class CourseListView(VisitSessionMixin, ListView):
    """Display all courses using Django's generic ListView."""

    model = Course
    template_name = "uni/courses_list.html"
    context_object_name = "courses"
    ordering = ["code"]

    def get_queryset(self) -> QuerySet[Course]:
        return super().get_queryset().select_related("professor")


class CourseCreateView(VisitSessionMixin, CreateView):
    """Create a new Course record."""

    model = Course
    form_class = CourseForm
    template_name = "uni/course_form.html"
    success_url = reverse_lazy("uni:courses_list")


class CourseUpdateView(VisitSessionMixin, LoginRequiredMixin, UpdateView):
    """Update an existing Course record (authenticated users only)."""

    model = Course
    form_class = CourseForm
    template_name = "uni/course_form.html"
    success_url = reverse_lazy("uni:courses_list")


class CourseDeleteView(VisitSessionMixin, LoginRequiredMixin, DeleteView):
    """Delete an existing Course record (authenticated users only)."""

    model = Course
    template_name = "uni/course_confirm_delete.html"
    context_object_name = "course"
    success_url = reverse_lazy("uni:courses_list")


class CourseDetailView(VisitSessionMixin, DetailView):
    """Display full details for a single course using Django's generic DetailView."""

    model = Course
    template_name = "uni/course_detail.html"
    context_object_name = "course"

    def get_queryset(self) -> QuerySet[Course]:
        return super().get_queryset().select_related("professor")
