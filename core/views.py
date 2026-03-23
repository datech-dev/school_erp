from django.shortcuts import render
from students.models import Student
from django.contrib.auth.decorators import login_required

@login_required
def dashboard_view(request):
    total_students = Student.objects.filter(
        school=request.user.school
    ).count()

    return render(request, "dashboard.html", {
        "total_students": total_students
    })