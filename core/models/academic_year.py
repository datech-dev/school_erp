from django.db import models
from .base import BaseModel
from .school import School


class AcademicYear(BaseModel):
    school = models.ForeignKey(
        School,
        on_delete=models.CASCADE,
        related_name="academic_years"
    )

    name = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField()
    is_current = models.BooleanField(default=False)

    class Meta:
        db_table = "academic_years"
        unique_together = ("school", "name")

    def __str__(self):
        return self.name