from django.test import TestCase


class ComputerRoutesTests(TestCase):
    """Verify routes for the computer department app."""

    def test_student_route(self) -> None:
        response = self.client.get("/Computer/Student", follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Student")

    def test_profesor_route(self) -> None:
        response = self.client.get("/Computer/Profesor", follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Profesor")

    def test_accountant_route(self) -> None:
        response = self.client.get("/Computer/Accountant", follow=True)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Accountant")
