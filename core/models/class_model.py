from django.db import models
from .base import BaseModel
from .school import School
from .branch import Branch
from .academic_year import AcademicYear


class Class(BaseModel):
    school = models.ForeignKey(
        School,
        on_delete=models.CASCADE,
        related_name="classes"
    )

    branch = models.ForeignKey(
        Branch,
        on_delete=models.CASCADE,
        related_name="classes"
    )

    academic_year = models.ForeignKey(
        AcademicYear,
        on_delete=models.CASCADE,
        related_name="classes"
    )

    name = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)

    class Meta:
        db_table = "classes"
        unique_together = ("branch", "academic_year", "name")

    def __str__(self):
        return self.name