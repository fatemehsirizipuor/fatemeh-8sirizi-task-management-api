from django.contrib.auth.models import User
from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework_simplejwt.tokens import AccessToken

from .models import Task


class TaskAccessTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user(username="owner", password="StrongPass!234")
        self.other = User.objects.create_user(username="other", password="StrongPass!234")
        self.task = Task.objects.create(owner=self.owner, title="Private task")
        self.client = APIClient()

    def authenticate(self, user):
        token = AccessToken.for_user(user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")

    def test_anonymous_user_cannot_list_tasks(self):
        response = self.client.get("/api/tasks/")
        self.assertEqual(response.status_code, 401)

    def test_user_only_sees_own_tasks(self):
        self.authenticate(self.other)
        response = self.client.get("/api/tasks/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 0)

    def test_owner_can_retrieve_task(self):
        self.authenticate(self.owner)
        response = self.client.get(f"/api/tasks/{self.task.id}/")
        self.assertEqual(response.status_code, 200)

    def test_other_user_cannot_retrieve_or_modify_task(self):
        self.authenticate(self.other)
        self.assertEqual(self.client.get(f"/api/tasks/{self.task.id}/").status_code, 404)
        self.assertEqual(
            self.client.patch(f"/api/tasks/{self.task.id}/", {"title": "Hacked"}, format="json").status_code,
            404,
        )
        self.task.refresh_from_db()
        self.assertEqual(self.task.title, "Private task")

    def test_authenticated_user_can_create_task(self):
        self.authenticate(self.owner)
        response = self.client.post(
            "/api/tasks/",
            {"title": "New task", "description": "Test", "status": "todo"},
            format="json",
        )
        self.assertEqual(response.status_code, 201, response.data)
        created = Task.objects.get(pk=response.data["id"])
        self.assertEqual(created.owner, self.owner)

    def test_user_can_update_and_delete_own_task(self):
        self.authenticate(self.owner)
        response = self.client.patch(
            f"/api/tasks/{self.task.id}/",
            {"status": "done"},
            format="json",
        )
        self.assertEqual(response.status_code, 200, response.data)
        self.task.refresh_from_db()
        self.assertEqual(self.task.status, Task.Status.DONE)

        response = self.client.delete(f"/api/tasks/{self.task.id}/")
        self.assertEqual(response.status_code, 204)
        self.assertFalse(Task.objects.filter(pk=self.task.pk).exists())
