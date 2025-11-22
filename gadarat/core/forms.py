from django import forms
from .models import Classroom


class ClassroomForm(forms.ModelForm):
    class Meta:
        model = Classroom
        fields = ["name", "year"]
        labels = {
            "name": "اسم الفصل",
            "year": "السنة الدراسية",
        }
from django import forms
from .models import Unit


from django import forms
from .models import Unit


class UnitForm(forms.ModelForm):
    class Meta:
        model = Unit
        fields = ["name", "classrooms", "teachers"]
        labels = {
            "name": "اسم الوحدة",
            "classrooms": "الفصول المرتبطة",
            "teachers": "المدرسين",
        }
        widgets = {
            "classrooms": forms.SelectMultiple(attrs={"class": "form-select"}),
            "teachers": forms.SelectMultiple(attrs={"class": "form-select"}),
        }
from django import forms
from .models import Teacher


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ["name"]
        labels = {
            "name": "اسم المدرس",
        }
        widgets = {
            "name": forms.TextInput(attrs={"class": "form-control"}),
        }


from django import forms
from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "code", "classroom"]
        labels = {
            "name": "اسم الطالب",
            "code": "كود الطالب",
            "classroom": "الفصل",
            
        }
        widgets = {
           
            "classroom": forms.Select(attrs={"class": "form-select"}),
        }
from django import forms
from .models import Exam, StudentExamResult


from django import forms
from .models import Exam


class ExamForm(forms.ModelForm):
    class Meta:
        model = Exam
        fields = [
            "unit",
            "classroom",
            "teacher",
            "date",
            "exam_type",
            "opportunity",
            "serial_number",
        ]
        labels = {
            "unit": "الوحدة المرتبطة",
            "exam_type": "نوع الامتحان",
            "teacher": "المدرس",
            "classroom": "الفصل",
            "date": "تاريخ الامتحان",
            "opportunity": "نوع الفرصة",
            "serial_number": "رقم الامتحان (الأول/الثاني/الثالث...)",
        }
        widgets = {
            "unit": forms.Select(attrs={"class": "form-select"}),
            "exam_type": forms.Select(attrs={"class": "form-select"}),
            "teacher": forms.Select(attrs={"class": "form-select"}),
            "classroom": forms.Select(attrs={"class": "form-select"}),
            "date": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "opportunity": forms.Select(attrs={"class": "form-select"}),
            "serial_number": forms.NumberInput(
                attrs={"class": "form-control", "min": 1}
            ),
        }


class StudentExamResultForm(forms.ModelForm):
    class Meta:
        model = StudentExamResult
        fields = ["student", "exam", "result", "date"]
        labels = {
            "student": "الطالب",
            "exam": "الامتحان",
        
            "result": "النتيجة",
            "date": "تاريخ الامتحان",
        }
        widgets = {
            "student": forms.Select(attrs={"class": "form-select"}),
            "exam": forms.Select(attrs={"class": "form-select"}),
            
            "result": forms.Select(attrs={"class": "form-select"}),
            "date": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
        }
