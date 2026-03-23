from django.contrib import admin
from django.urls import path, include
from core.views import dashboard_view
from django.contrib.auth import views as auth_views
from django.shortcuts import redirect


urlpatterns = [
    # Home → redirect to login
    path("", lambda request: redirect("login")),

    # Admin
    path("admin/", admin.site.urls),

    # Authentication
    path("login/", auth_views.LoginView.as_view(
        template_name="auth/login.html"
    ), name="login"),

    path("logout/", auth_views.LogoutView.as_view(), name="logout"),

    # Dashboard
    path("dashboard/", dashboard_view, name="dashboard"),

    # Students module
    path("students/", include("students.urls")),
]