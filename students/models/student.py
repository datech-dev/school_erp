# students/models/student.py

from django.db import models
from django.utils import timezone
from core.models import School, Branch, AcademicYear, Class, Section
from core.models.base import BaseModel


class Student(BaseModel):

    # --------------------------------
    # School Structure
    # --------------------------------
    school = models.ForeignKey(
        School,
        on_delete=models.CASCADE,
        related_name="students"
    )

    branch = models.ForeignKey(
        Branch,
        on_delete=models.CASCADE,
        related_name="students"
    )

    academic_year = models.ForeignKey(
        AcademicYear,
        on_delete=models.CASCADE,
        related_name="students"
    )

    class_obj = models.ForeignKey(
        Class,
        on_delete=models.CASCADE,
        related_name="students"
    )

    section = models.ForeignKey(
        Section,
        on_delete=models.CASCADE,
        related_name="students"
    )

    # --------------------------------
    # Identity
    # --------------------------------
    admission_no = models.CharField(max_length=50)
    roll_number = models.CharField(max_length=20, null=True, blank=True)

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100, null=True, blank=True)

    gender = models.CharField(
        max_length=10,
        choices=(
            ("male", "Male"),
            ("female", "Female"),
            ("other", "Other"),
        ),
    )

    date_of_birth = models.DateField()

    # --------------------------------
    # Admission Details
    # --------------------------------
    admission_date = models.DateField(default=timezone.now)

    status = models.CharField(
        max_length=20,
        choices=(
            ("active", "Active"),
            ("graduated", "Graduated"),
            ("left", "Left"),
            ("inactive", "Inactive"),
        ),
        default="active"
    )

    # --------------------------------
    # Contact
    # --------------------------------
    email = models.EmailField(null=True, blank=True)
    phone = models.CharField(max_length=20, null=True, blank=True)
    address = models.TextField(null=True, blank=True)

    class Meta:
        db_table = "students"
        unique_together = ("school", "admission_no")
        indexes = [
            models.Index(fields=["admission_no"]),
            models.Index(fields=["status"]),
        ]

    def __str__(self):
        return f"{self.first_name} {self.last_name or ''}".strip()

    # --------------------------------
    # Business Logic
    # --------------------------------

    def full_name(self):
        return f"{self.first_name} {self.last_name or ''}".strip()

    def is_active(self):
        return self.status == "active"