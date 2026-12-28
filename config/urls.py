from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


def api_root(request):
    return JsonResponse({
        "message": "Task Management API is running.",
        "authentication": {
            "register": "/api/auth/register/",
            "token": "/api/auth/token/",
            "token_refresh": "/api/auth/token/refresh/",
        },
        "tasks": "/api/tasks/",
        "admin": "/admin/",
    })


urlpatterns = [
    path("", api_root, name="api-root"),
    path("admin/", admin.site.urls),
    path("api/auth/register/", include("accounts.urls")),
    path("api/auth/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/auth/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    path("api/tasks/", include("tasks.urls")),
]
