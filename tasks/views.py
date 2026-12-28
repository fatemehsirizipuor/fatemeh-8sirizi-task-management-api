from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Task
from .permissions import IsTaskOwner
from .serializers import TaskSerializer


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, IsTaskOwner]
    filterset_fields = ("status", "due_date")
    search_fields = ("title", "description")
    ordering_fields = ("created_at", "updated_at", "due_date", "title")
    ordering = ("-created_at",)

    def get_queryset(self):
        # Scope every list/detail operation to the signed-in user.
        return Task.objects.filter(owner=self.request.user).select_related("owner")

    def perform_create(self, serializer):
        # Never trust an owner value supplied by the client.
        serializer.save(owner=self.request.user)
