from django.db import models
from .base import BaseModel
from .class_model import Class


class Section(BaseModel):
    class_obj = models.ForeignKey(
        Class,
        on_delete=models.CASCADE,
        related_name="sections"
    )

    name = models.CharField(max_length=50)
    capacity = models.IntegerField(null=True, blank=True)

    class Meta:
        db_table = "sections"
        unique_together = ("class_obj", "name")

    def __str__(self):
        return f"{self.name} - {self.class_obj.name}"