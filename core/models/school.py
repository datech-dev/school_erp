from django.db import models
from django.utils import timezone
from .base import BaseModel


class School(BaseModel):
    """
    Root entity of ERP.
    Every other domain model must be linked to School.
    """

    # -----------------------------
    # Identity
    # -----------------------------
    name = models.CharField(max_length=255)
    code = models.CharField(max_length=50, unique=True)

    # -----------------------------
    # Contact Information
    # -----------------------------
    email = models.EmailField(null=True, blank=True)
    phone = models.CharField(max_length=20, null=True, blank=True)
    address = models.TextField(null=True, blank=True)

    # -----------------------------
    # Subscription Management
    # -----------------------------
    subscription_plan = models.CharField(max_length=100, null=True, blank=True)
    subscription_start = models.DateField(null=True, blank=True)
    subscription_end = models.DateField(null=True, blank=True)

    max_students = models.PositiveIntegerField(null=True, blank=True)

    # -----------------------------
    # Status
    # -----------------------------
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "schools"
        ordering = ["name"]
        indexes = [
            models.Index(fields=["code"]),
            models.Index(fields=["is_active"]),
        ]

    def __str__(self):
        return self.name
    
    def is_subscription_active(self):
        if not self.subscription_end:
            return False
        return self.subscription_end >= timezone.now().date()

    def can_add_student(self):
        if not self.max_students:
            return True
        current_students = self.students.count()
        return current_students < self.max_students