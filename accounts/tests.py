from django.contrib.auth.models import User
from django.test import TestCase
from rest_framework.test import APIClient


class RegistrationTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_registration_creates_user(self):
        response = self.client.post(
            "/api/auth/register/",
            {
                "username": "sampleuser",
                "email": "sample@example.com",
                "password": "StrongPass!234",
            },
            format="json",
        )
        self.assertEqual(response.status_code, 201, response.data)
        self.assertTrue(User.objects.filter(username="sampleuser").exists())
        self.assertFalse(response.data.get("password"))

    def test_duplicate_email_is_rejected(self):
        User.objects.create_user(username="first", email="same@example.com", password="StrongPass!234")
        response = self.client.post(
            "/api/auth/register/",
            {
                "username": "second",
                "email": "SAME@example.com",
                "password": "AnotherStrong!456",
            },
            format="json",
        )
        self.assertEqual(response.status_code, 400)
