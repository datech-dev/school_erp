from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    model = User

    list_display = (
        "email",
        "first_name",
        "last_name",
        "school",
        "branch",
        "is_staff",
        "is_super_admin",
        "is_active",
    )

    ordering = ("email",)

    fieldsets = (
        (None, {"fields": ("email", "password")}),
        ("Personal Info", {"fields": ("first_name", "last_name")}),
        ("School Info", {"fields": ("school", "branch")}),
        (
            "Permissions",
            {
                "fields": (
                    "is_staff",
                    "is_super_admin",
                    "is_active",
                    "groups",
                    "user_permissions",
                )
            },
        ),
    )

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": (
                "email",
                "password1",
                "password2",
                "school",
                "branch",
                "is_staff",
                "is_super_admin",
                "is_active",
            ),
        }),
    )

    search_fields = ("email",)