from django.contrib import admin
from django.test import TestCase
from django.urls import reverse

from .models import Course, Professor


class UniSession3Tests(TestCase):
    """Verify models, admin, Hamava Tailwind page, and professor/course template views."""

    def setUp(self) -> None:
        self.professor = Professor.objects.create(
            first_name="علی",
            last_name="محمدی",
            professor_code="P100",
            department="مهندسی کامپیوتر",
        )
        self.course = Course.objects.create(
            title="کارگاه برنامه‌نویسی وب",
            code="CE301",
            units=2,
            professor=self.professor,
        )

    def test_models_registered_in_admin(self) -> None:
        self.assertIn(Professor, admin.site._registry)
        self.assertIn(Course, admin.site._registry)

    def test_hamava_login_page(self) -> None:
        response = self.client.get(reverse("uni:hamava_login"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "سامانه جامع آموزشی هم آوا")
        self.assertContains(response, "ورود به سامانه")
        self.assertContains(response, "ثبت‌نام پذیرفته‌شدگان")
        self.assertContains(response, "اطلاعیه")

    def test_professors_list_view(self) -> None:
        response = self.client.get(reverse("uni:professors_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "علی محمدی")
        self.assertContains(response, reverse("uni:professor_courses", args=[self.professor.pk]))

    def test_professor_courses_view(self) -> None:
        response = self.client.get(reverse("uni:professor_courses", args=[self.professor.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "کارگاه برنامه‌نویسی وب")
        self.assertContains(response, reverse("uni:course_detail", args=[self.course.pk]))

    def test_course_detail_view(self) -> None:
        response = self.client.get(reverse("uni:course_detail", args=[self.course.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "CE301")
        self.assertContains(response, "کارگاه برنامه‌نویسی وب")
        self.assertContains(response, "علی محمدی")
