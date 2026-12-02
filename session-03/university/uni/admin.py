from django.contrib import admin

from .models import Course, Professor


@admin.register(Professor)
class ProfessorAdmin(admin.ModelAdmin):
    list_display = ("professor_code", "first_name", "last_name", "department")
    search_fields = ("professor_code", "first_name", "last_name")
    list_filter = ("department",)


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("code", "title", "units", "professor")
    search_fields = ("code", "title", "professor__first_name", "professor__last_name")
    list_filter = ("units", "professor")
