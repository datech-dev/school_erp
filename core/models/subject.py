from django.db import models
from .base import BaseModel
from .school import School


class Subject(BaseModel):
    school = models.ForeignKey(
        School,
        on_delete=models.CASCADE,
        related_name="subjects"
    )

    name = models.CharField(max_length=100)
    code = models.CharField(max_length=50, null=True, blank=True)

    class Meta:
        db_table = "subjects"
        unique_together = ("school", "name")

    def __str__(self):
        return self.name