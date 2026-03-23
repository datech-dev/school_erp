from django.contrib import admin
from .models import Student, Guardian, StudentGuardian
from core.models import Section


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        "first_name",
        "last_name",
        "admission_no",
        "school",
        "class_obj",
        "section",
    )

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_super_admin:
            return qs
        return qs.filter(school=request.user.school)

    def get_exclude(self, request, obj=None):
        if not request.user.is_super_admin:
            return ("school",)
        return ()

    def formfield_for_foreignkey(self, db_field, request, **kwargs):

        if not request.user.is_super_admin and request.user.school:

            if db_field.name == "branch":
                kwargs["queryset"] = request.user.school.branches.all()

            if db_field.name == "academic_year":
                kwargs["queryset"] = request.user.school.academic_years.all()

            if db_field.name == "class_obj":
                kwargs["queryset"] = request.user.school.classes.all()

            if db_field.name == "section":
                kwargs["queryset"] = Section.objects.filter(
                    class_obj__school=request.user.school
                )

        return super().formfield_for_foreignkey(db_field, request, **kwargs)

    def save_model(self, request, obj, form, change):
        if not request.user.is_super_admin:
            obj.school = request.user.school
        super().save_model(request, obj, form, change)


# -------------------------
# Guardian Admin
# -------------------------

@admin.register(Guardian)
class GuardianAdmin(admin.ModelAdmin):
    list_display = (
        "first_name",
        "last_name",
        "phone",
        "email",
        "school",
    )


# -------------------------
# StudentGuardian Admin
# -------------------------

@admin.register(StudentGuardian)
class StudentGuardianAdmin(admin.ModelAdmin):
    list_display = (
        "student",
        "guardian",
        "relationship",
        "is_primary",
    )