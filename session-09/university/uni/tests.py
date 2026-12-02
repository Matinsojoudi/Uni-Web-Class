import json

from django.contrib.auth import get_user_model
from django.core import mail
from django.test import TestCase
from django.urls import reverse

from .models import Course, Professor

User = get_user_model()


class UniSession9FeaturesTests(TestCase):
    """Verify session visit tracking, cookie teaching-course selection, and email password reset."""

    def setUp(self) -> None:
        self.user = User.objects.create_user(
            username="teacher1",
            email="teacher1@example.com",
            password="StrongPass123!",
        )
        self.professor = Professor.objects.create(
            first_name="علی",
            last_name="محمدیان",
            professor_code="P100",
            department="مهندسی کامپیوتر",
        )
        self.course = Course.objects.create(
            title="کارگاه برنامه‌نویسی وب",
            code="1234AB",
            units=2,
            professor=self.professor,
        )

    def test_visit_count_and_last_visit_stored_in_session(self) -> None:
        resp1 = self.client.get(reverse("uni:professors_list"))
        self.assertEqual(resp1.status_code, 200)
        self.assertEqual(self.client.session.get("visit_count"), 1)
        self.assertIsNotNone(self.client.session.get("last_visit"))

        resp2 = self.client.get(reverse("uni:courses_list"))
        self.assertEqual(resp2.status_code, 200)
        self.assertEqual(self.client.session.get("visit_count"), 2)
        self.assertContains(resp2, "تعداد بازدیدهای شما (Session):")

    def test_professor_teaching_course_saved_in_cookie(self) -> None:
        select_url = reverse("uni:professor_select_course", args=[self.professor.pk])
        post_resp = self.client.post(
            select_url,
            {"course_id": self.course.pk, "action": "add"},
        )
        cookie_name = f"teaching_courses_{self.professor.pk}"
        self.assertIn(cookie_name, post_resp.cookies)
        self.assertEqual(json.loads(post_resp.cookies[cookie_name].value), [self.course.pk])

        detail_resp = self.client.get(reverse("uni:professor_courses", args=[self.professor.pk]))
        self.assertEqual(detail_resp.status_code, 200)
        self.assertContains(detail_resp, "اخذ شده")

    def test_password_reset_email_flow(self) -> None:
        resp = self.client.post(
            reverse("uni:password_reset"),
            {"email": "teacher1@example.com"},
        )
        self.assertRedirects(resp, reverse("uni:password_reset_done"))
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn("teacher1@example.com", mail.outbox[0].to)
