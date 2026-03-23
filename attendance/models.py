from django.db import models
from core.models import BaseModel, School, Branch, AcademicYear, Class, Section
from students.models import Student
from accounts.models import User


class Attendance(BaseModel):
    school = models.ForeignKey(School, on_delete=models.CASCADE)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE)
    academic_year = models.ForeignKey(AcademicYear, on_delete=models.CASCADE)

    class_obj = models.ForeignKey(Class, on_delete=models.CASCADE)
    section = models.ForeignKey(Section, on_delete=models.CASCADE)

    attendance_date = models.DateField()

    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)

    class Meta:
        unique_together = ('class_obj', 'section', 'attendance_date')

    def __str__(self):
        return f"{self.attendance_date} - {self.class_obj.name}"


class AttendanceRecord(BaseModel):
    attendance = models.ForeignKey(Attendance, on_delete=models.CASCADE)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)

    status = models.CharField(max_length=20)  # present, absent, leave
    remarks = models.TextField(null=True, blank=True)

    class Meta:
        unique_together = ('attendance', 'student')