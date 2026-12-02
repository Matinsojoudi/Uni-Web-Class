from typing import Any

from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.db.models import QuerySet
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, TemplateView, UpdateView

from .forms import CourseForm, ProfessorForm
from .models import Course, Professor


class UserLoginView(LoginView):
    """Class-based login view for authenticated CRUD actions."""

    template_name = "uni/login.html"


class UserLogoutView(LogoutView):
    """Class-based logout view."""

    next_page = reverse_lazy("uni:hamava_login")


class HamavaLoginView(TemplateView):
    """Render the Urmia University Hamava portal home/login page."""

    template_name = "uni/hamava_login.html"


class RecordsListView(TemplateView):
    """Display all Professor and Course records in striped Bootstrap tables."""

    template_name = "uni/records_list.html"

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["professors"] = Professor.objects.prefetch_related("courses").order_by("professor_code")
        context["courses"] = Course.objects.select_related("professor").order_by("code")
        return context


class ProfessorListView(ListView):
    """Display all professors using Django's generic ListView."""

    model = Professor
    template_name = "uni/professors_list.html"
    context_object_name = "professors"
    ordering = ["last_name", "first_name"]

    def get_queryset(self) -> QuerySet[Professor]:
        return super().get_queryset().prefetch_related("courses")


class ProfessorCreateView(CreateView):
    """Create a new Professor record."""

    model = Professor
    form_class = ProfessorForm
    template_name = "uni/professor_form.html"
    success_url = reverse_lazy("uni:professors_list")


class ProfessorUpdateView(LoginRequiredMixin, UpdateView):
    """Update an existing Professor record (authenticated users only)."""

    model = Professor
    form_class = ProfessorForm
    template_name = "uni/professor_form.html"
    success_url = reverse_lazy("uni:professors_list")


class ProfessorDeleteView(LoginRequiredMixin, DeleteView):
    """Delete an existing Professor record (authenticated users only)."""

    model = Professor
    template_name = "uni/professor_confirm_delete.html"
    context_object_name = "professor"
    success_url = reverse_lazy("uni:professors_list")


class ProfessorCoursesView(ListView):
    """Display courses taught by a specific professor using generic ListView."""

    model = Course
    template_name = "uni/professor_courses.html"
    context_object_name = "courses"

    def get_queryset(self) -> QuerySet[Course]:
        self.professor = get_object_or_404(Professor, pk=self.kwargs["pk"])
        return Course.objects.filter(professor=self.professor).order_by("code")

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["professor"] = self.professor
        return context


class CourseListView(ListView):
    """Display all courses using Django's generic ListView."""

    model = Course
    template_name = "uni/courses_list.html"
    context_object_name = "courses"
    ordering = ["code"]

    def get_queryset(self) -> QuerySet[Course]:
        return super().get_queryset().select_related("professor")


class CourseCreateView(CreateView):
    """Create a new Course record."""

    model = Course
    form_class = CourseForm
    template_name = "uni/course_form.html"
    success_url = reverse_lazy("uni:courses_list")


class CourseUpdateView(LoginRequiredMixin, UpdateView):
    """Update an existing Course record (authenticated users only)."""

    model = Course
    form_class = CourseForm
    template_name = "uni/course_form.html"
    success_url = reverse_lazy("uni:courses_list")


class CourseDeleteView(LoginRequiredMixin, DeleteView):
    """Delete an existing Course record (authenticated users only)."""

    model = Course
    template_name = "uni/course_confirm_delete.html"
    context_object_name = "course"
    success_url = reverse_lazy("uni:courses_list")


class CourseDetailView(DetailView):
    """Display full details for a single course using Django's generic DetailView."""

    model = Course
    template_name = "uni/course_detail.html"
    context_object_name = "course"

    def get_queryset(self) -> QuerySet[Course]:
        return super().get_queryset().select_related("professor")
