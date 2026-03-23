from django.db import models
from .base import BaseModel
from .school import School


class SchoolSetting(BaseModel):
    school = models.OneToOneField(
        School,
        on_delete=models.CASCADE,
        related_name="settings"
    )

    timezone = models.CharField(max_length=100, default="UTC")
    currency = models.CharField(max_length=10, default="INR")

    attendance_type = models.CharField(
        max_length=20,
        choices=(
            ("daily", "Daily"),
            ("period", "Period Wise"),
        ),
        default="daily"
    )

    class Meta:
        db_table = "school_settings"

    def __str__(self):
        return f"Settings - {self.school.name}"