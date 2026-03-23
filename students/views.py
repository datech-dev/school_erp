
from django.shortcuts import render
from .models import Student

def student_list_view(request):
    students = Student.objects.filter(
        school=request.user.school
    )

    return render(request, "students/student_list.html", {
        "students": students
    })