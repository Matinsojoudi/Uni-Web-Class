from django.test import TestCase
from django.urls import reverse

from .models import Course, Professor


class UniSession6FormsAndValidatorsTests(TestCase):
    """Verify Professor/Course creation forms and custom validators."""

    def setUp(self) -> None:
        self.professor = Professor.objects.create(
            first_name="علی",
            last_name="محمدیان",
            professor_code="P100",
            department="مهندسی کامپیوتر",
        )

    def test_create_professor_valid_last_name_length(self) -> None:
        response = self.client.post(
            reverse("uni:professor_create"),
            {
                "first_name": "سارا",
                "last_name": "احمدیان",  # 7 chars (between 5 and 10)
                "professor_code": "P200",
                "department": "مهندسی کامپیوتر",
            },
        )
        self.assertRedirects(response, reverse("uni:professors_list"))
        self.assertTrue(Professor.objects.filter(professor_code="P200").exists())

    def test_create_professor_invalid_short_last_name(self) -> None:
        response = self.client.post(
            reverse("uni:professor_create"),
            {
                "first_name": "سارا",
                "last_name": "راد",  # 3 chars (< 5)
                "professor_code": "P201",
                "department": "مهندسی کامپیوتر",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Professor.objects.filter(professor_code="P201").exists())
        self.assertContains(response, "طول نام خانوادگی استاد باید بین ۵ تا ۱۰ حرف باشد.")

    def test_create_professor_invalid_long_last_name(self) -> None:
        response = self.client.post(
            reverse("uni:professor_create"),
            {
                "first_name": "سارا",
                "last_name": "امیرعبداللهیان",  # > 10 chars
                "professor_code": "P202",
                "department": "مهندسی کامپیوتر",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Professor.objects.filter(professor_code="P202").exists())

    def test_create_course_valid_code_format(self) -> None:
        response = self.client.post(
            reverse("uni:course_create"),
            {
                "title": "مهندسی نرم‌افزار",
                "code": "1234AB",
                "units": 3,
                "professor": self.professor.pk,
            },
        )
        self.assertRedirects(response, reverse("uni:courses_list"))
        self.assertTrue(Course.objects.filter(code="1234AB").exists())

    def test_create_course_invalid_code_formats(self) -> None:
        for bad_code in ["AB1234", "123AB", "1234ab", "12345A", "۱۲۳۴AB"]:
            response = self.client.post(
                reverse("uni:course_create"),
                {
                    "title": "درس تستی",
                    "code": bad_code,
                    "units": 3,
                    "professor": self.professor.pk,
                },
            )
            self.assertEqual(response.status_code, 200)
            self.assertFalse(Course.objects.filter(code=bad_code).exists())
