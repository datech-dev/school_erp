# students/models/student_guardian.py

from django.db import models
from core.models.base import BaseModel
from .student import Student
from .guardian import Guardian


class StudentGuardian(BaseModel):

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name="guardian_links"
    )

    guardian = models.ForeignKey(
        Guardian,
        on_delete=models.CASCADE,
        related_name="student_links"
    )

    relationship = models.CharField(
        max_length=20,
        choices=(
            ("father", "Father"),
            ("mother", "Mother"),
            ("guardian", "Guardian"),
            ("other", "Other"),
        )
    )

    is_primary = models.BooleanField(default=False)

    class Meta:
        db_table = "student_guardians"
        unique_together = ("student", "guardian")

    def __str__(self):
        return f"{self.student} - {self.relationship}"