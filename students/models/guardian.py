# students/models/guardian.py

from django.db import models
from core.models import School
from core.models.base import BaseModel


class Guardian(BaseModel):

    school = models.ForeignKey(
        School,
        on_delete=models.CASCADE,
        related_name="guardians"
    )

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100, null=True, blank=True)

    phone = models.CharField(max_length=20)
    email = models.EmailField(null=True, blank=True)

    occupation = models.CharField(max_length=100, null=True, blank=True)
    address = models.TextField(null=True, blank=True)

    class Meta:
        db_table = "guardians"
        indexes = [
            models.Index(fields=["phone"]),
        ]

    def __str__(self):
        return f"{self.first_name} {self.last_name or ''}".strip()