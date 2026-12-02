from django.contrib import admin
from django.test import TestCase

from .models import Course, Professor


class UniModelsAndAdminTests(TestCase):
    """Verify Professor and Course models, admin registration, and Hamava login page."""

    def test_professor_and_course_creation(self) -> None:
        professor = Professor.objects.create(
            first_name="علی",
            last_name="محمدی",
            professor_code="P100",
            department="مهندسی کامپیوتر",
        )
        course = Course.objects.create(
            title="برنامه‌نویسی وب",
            code="CE301",
            units=3,
            professor=professor,
        )
        self.assertEqual(course.professor, professor)
        self.assertEqual(professor.courses.count(), 1)

    def test_models_registered_in_admin(self) -> None:
        self.assertIn(Professor, admin.site._registry)
        self.assertIn(Course, admin.site._registry)

    def test_hamava_login_page(self) -> None:
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "شماره دانشجویی")
        self.assertContains(response, "رمز عبور")
        self.assertContains(response, "اطلاعیه‌های آموزشی")
