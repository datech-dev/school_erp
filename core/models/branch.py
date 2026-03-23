from django.db import models
from .base import BaseModel
from .school import School


class Branch(BaseModel):
    school = models.ForeignKey(
        School,
        on_delete=models.CASCADE,
        related_name="branches"
    )

    name = models.CharField(max_length=255)
    code = models.CharField(max_length=50, null=True, blank=True)

    address = models.TextField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "branches"
        unique_together = ("school", "name")

    def __str__(self):
        return f"{self.name} - {self.school.name}"