from django.contrib import admin
from .models import Classroom, Unit, Student, Exam, StudentExamResult, Attendance

admin.site.register(Classroom)
admin.site.register(Unit)
admin.site.register(Student)
admin.site.register(Exam)
admin.site.register(StudentExamResult)
admin.site.register(Attendance)
