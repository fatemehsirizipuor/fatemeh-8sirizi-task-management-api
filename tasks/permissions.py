from rest_framework.permissions import BasePermission


class IsTaskOwner(BasePermission):
    """Allow access only to the user who owns the task."""

    def has_object_permission(self, request, view, obj):
        return bool(request.user and request.user.is_authenticated and obj.owner_id == request.user.id)
