from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Course, Professor

User = get_user_model()


class UniSession8AuthCrudAndBaseTemplateTests(TestCase):
    """Verify CBV CRUD with LoginRequiredMixin and shared base.html header/footer."""

    def setUp(self) -> None:
        self.user = User.objects.create_user(username="teacher1", password="StrongPass123!")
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

    def test_base_template_shared_header_and_footer_on_display_pages(self) -> None:
        for url in [
            reverse("uni:records_list"),
            reverse("uni:professors_list"),
            reverse("uni:courses_list"),
            reverse("uni:professor_courses", args=[self.professor.pk]),
            reverse("uni:course_detail", args=[self.course.pk]),
        ]:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 200)
            self.assertContains(response, "سامانه جامع آموزشی هم آوا")
            self.assertContains(response, "Uni Web Class &copy; 2026")

    def test_anonymous_user_cannot_update_or_delete(self) -> None:
        protected_urls = [
            reverse("uni:professor_update", args=[self.professor.pk]),
            reverse("uni:professor_delete", args=[self.professor.pk]),
            reverse("uni:course_update", args=[self.course.pk]),
            reverse("uni:course_delete", args=[self.course.pk]),
        ]
        for url in protected_urls:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 302)
            self.assertIn(reverse("uni:login"), response.url)

    def test_authenticated_user_can_update_and_delete_professor(self) -> None:
        self.client.force_login(self.user)
        update_resp = self.client.post(
            reverse("uni:professor_update", args=[self.professor.pk]),
            {
                "first_name": "علی",
                "last_name": "حسینیان",
                "professor_code": "P100",
                "department": "مهندسی کامپیوتر",
            },
        )
        self.assertRedirects(update_resp, reverse("uni:professors_list"))
        self.professor.refresh_from_db()
        self.assertEqual(self.professor.last_name, "حسینیان")

        delete_resp = self.client.post(reverse("uni:professor_delete", args=[self.professor.pk]))
        self.assertRedirects(delete_resp, reverse("uni:professors_list"))
        self.assertFalse(Professor.objects.filter(pk=self.professor.pk).exists())

    def test_authenticated_user_can_update_and_delete_course(self) -> None:
        self.client.force_login(self.user)
        update_resp = self.client.post(
            reverse("uni:course_update", args=[self.course.pk]),
            {
                "title": "مهندسی وب پیشرفته",
                "code": "5678CD",
                "units": 3,
                "professor": self.professor.pk,
            },
        )
        self.assertRedirects(update_resp, reverse("uni:courses_list"))
        self.course.refresh_from_db()
        self.assertEqual(self.course.code, "5678CD")

        delete_resp = self.client.post(reverse("uni:course_delete", args=[self.course.pk]))
        self.assertRedirects(delete_resp, reverse("uni:courses_list"))
        self.assertFalse(Course.objects.filter(pk=self.course.pk).exists())
