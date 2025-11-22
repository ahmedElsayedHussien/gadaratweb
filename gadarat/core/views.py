from django.shortcuts import render, redirect
from .forms import ClassroomForm
from django.shortcuts import render
from django.contrib.auth.decorators import login_required


@login_required
def home(request):
    return render(request, "core/home.html")


@login_required
def create_classroom(request):
    if request.method == "POST":
        form = ClassroomForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("classroom_list")  # غيرها حسب اسم صفحة العرض عندك
    else:
        form = ClassroomForm()
    return render(request, "core/create_classroom.html", {"form": form})
from django.shortcuts import render
from .models import Classroom
from .models import Classroom


@login_required
def delete_classroom(request, classroom_id):
    classroom = get_object_or_404(Classroom, pk=classroom_id)
    # تحقق: هل يوجد امتحانات مرتبطة بهذا الفصل؟
    exams_count = classroom.exam_set.count()
    # تحقق: هل يوجد طالب في هذا الفصل لديه نتيجة امتحان؟
    students_ids = list(classroom.students.values_list("id", flat=True))
    results_count = 0
    if students_ids:
        from .models import StudentExamResult

        results_count = StudentExamResult.objects.filter(
            student_id__in=students_ids
        ).count()
    error = None
    if request.method == "POST":
        if exams_count > 0 or results_count > 0:
            error = (
                "لا يمكن حذف الفصل لأنه مرتبط بامتحانات أو يوجد طلاب له نتائج امتحان."
            )
        else:
            classroom.delete()
            return redirect("classroom_list")
    return render(
        request,
        "core/confirm_delete.html",
        {"object": classroom, "object_type": "فصل دراسي", "error": error},
    )


@login_required
def classroom_list(request):
    classrooms = Classroom.objects.all()
    return render(request, "core/classroom_list.html", {"classrooms": classrooms})
from django.shortcuts import render, get_object_or_404, redirect
from .models import Classroom
from .forms import ClassroomForm


@login_required
def edit_classroom(request, pk):
    classroom = get_object_or_404(Classroom, pk=pk)
    if request.method == "POST":
        form = ClassroomForm(request.POST, instance=classroom)
        if form.is_valid():
            form.save()
            return redirect("classroom_list")
    else:
        form = ClassroomForm(instance=classroom)
    return render(
        request, "core/edit_classroom.html", {"form": form, "classroom": classroom}
    )
from django.shortcuts import render, redirect
from .forms import UnitForm


@login_required
def create_unit(request):
    if request.method == "POST":
        form = UnitForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("unit_list")  # صفحة عرض كل الوحدات
    else:
        form = UnitForm()
    return render(request, "core/create_unit.html", {"form": form})
from .models import Unit

from .models import Unit


@login_required
def delete_unit(request, unit_id):
    unit = get_object_or_404(Unit, pk=unit_id)
    exams_count = unit.exam_set.count()
    error = None
    if request.method == "POST":
        if exams_count > 0:
            error = "لا يمكن حذف الوحدة لأنها مرتبطة بامتحانات."
        else:
            unit.delete()
            return redirect("unit_list")
    return render(
        request,
        "core/confirm_delete.html",
        {"object": unit, "object_type": "وحدة دراسية", "error": error},
    )


@login_required
def unit_list(request):
    units = Unit.objects.all()
    return render(request, "core/unit_list.html", {"units": units})
from django.shortcuts import render, get_object_or_404, redirect
from .models import Unit
from .forms import UnitForm


@login_required
def edit_unit(request, pk):
    unit = get_object_or_404(Unit, pk=pk)
    if request.method == "POST":
        form = UnitForm(request.POST, instance=unit)
        if form.is_valid():
            form.save()
            return redirect("unit_list")
    else:
        form = UnitForm(instance=unit)
    return render(request, "core/edit_unit.html", {"form": form, "unit": unit})
from .forms import StudentForm


@login_required
def create_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("student_list")
    else:
        form = StudentForm()
    return render(request, "core/create_student.html", {"form": form})
from .models import Student


@login_required
def student_list(request):
    students = Student.objects.all()
    return render(request, "core/student_list.html", {"students": students})
from .models import Student
from .forms import StudentForm

from django.shortcuts import render, get_object_or_404, redirect


@login_required
def edit_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect("student_list")
    else:
        form = StudentForm(instance=student)
    return render(request, "core/edit_student.html", {"form": form, "student": student})
from .forms import ExamForm
from .models import Exam


from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect


@login_required
def create_exam(request):
    error = None
    units = Unit.objects.all()
    if request.method == "POST":
        form = ExamForm(request.POST)
        if form.is_valid():
            unit = form.cleaned_data["unit"]
            classroom = form.cleaned_data["classroom"]
            teacher = form.cleaned_data["teacher"]
            date = form.cleaned_data["date"]
            exam_type = form.cleaned_data["exam_type"]
            opportunity = form.cleaned_data["opportunity"]  # جديد!

            # تحقق إذا يوجد امتحان بنفس خصائص الفرصة
            exists = Exam.objects.filter(
                unit=unit,
                classroom=classroom,
                teacher=teacher,
                date=date,
                exam_type=exam_type,
                opportunity=opportunity,  # التحقق حسب الفرصة أيضاً
            ).exists()

            if exists:
                error = "يوجد بالفعل امتحان بهذا النوع والوحدة والفصل والمدرس ونوع الفرصة في هذا اليوم!"
            else:
                form.save()
                return redirect("exam_list")
    else:
        form = ExamForm()
    return render(
        request, "core/create_exam.html", {"form": form, "units": units, "error": error}
    )


from django.shortcuts import render, get_object_or_404, redirect
from .forms import ExamForm
from .models import Exam


from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render, redirect


@login_required
def edit_exam(request, pk):
    exam = get_object_or_404(Exam, pk=pk)
    error = None
    units = Unit.objects.all()
    if request.method == "POST":
        form = ExamForm(request.POST, instance=exam)
        if form.is_valid():
            unit = form.cleaned_data["unit"]
            classroom = form.cleaned_data["classroom"]
            teacher = form.cleaned_data["teacher"]
            date = form.cleaned_data["date"]
            exam_type = form.cleaned_data["exam_type"]

            exists = (
                Exam.objects.filter(
                    unit=unit,
                    classroom=classroom,
                    teacher=teacher,
                    date=date,
                    exam_type=exam_type,
                )
                .exclude(pk=exam.pk)
                .exists()
            )

            if exists:
                error = (
                    "يوجد بالفعل امتحان بهذا النوع للوحدة والفصل والمدرس في هذا اليوم!"
                )
            else:
                form.save()
                return redirect("exam_list")
    else:
        form = ExamForm(instance=exam)
    return render(
        request,
        "core/edit_exam.html",
        {"form": form, "exam": exam, "units": units, "error": error},
    )


from .models import Exam, Unit, Teacher, Classroom


@login_required
def exam_list(request):

    exams =  Exam.objects.all()
    unit_id = request.GET.get("unit")
    classroom_id = request.GET.get("classroom")
    teacher_id = request.GET.get("teacher")
    serial_number = request.GET.get("serial_number")
    if serial_number:
        exams = exams.filter(serial_number=serial_number)

    if unit_id:
        exams = exams.filter(unit_id=unit_id)
    if classroom_id:
        exams = exams.filter(classroom_id=classroom_id)
    if teacher_id:
        exams = exams.filter(teacher_id=teacher_id)

    units = Unit.objects.all()
    teachers = Teacher.objects.all()
    classrooms = Classroom.objects.all()

    context = {
        "exams": exams,
        "units": units,
        "teachers": teachers,
        "classrooms": classrooms,
        "selected_unit": unit_id,
        "selected_teacher": teacher_id,
        "selected_classroom": classroom_id,
    }
    return render(request, "core/exam_list.html", context)


from .forms import StudentExamResultForm
from .models import StudentExamResult


from .models import StudentExamResult, Exam, Unit, Teacher, Classroom, Student


@login_required
def student_exam_result_list(request):
    results = StudentExamResult.objects.select_related("student", "exam")

    unit_id = request.GET.get("unit")
    classroom_id = request.GET.get("classroom")
    teacher_id = request.GET.get("teacher")
    student_id = request.GET.get("student")
    exam_id = request.GET.get("exam")
    opportunity = request.GET.get("opportunity")
    result_val = request.GET.get("result")

    if unit_id:
        results = results.filter(exam__unit_id=unit_id)
    if classroom_id:
        results = results.filter(exam__classroom_id=classroom_id)
    if teacher_id:
        results = results.filter(exam__teacher_id=teacher_id)
    if student_id:
        results = results.filter(student_id=student_id)
    if exam_id:
        results = results.filter(exam_id=exam_id)
    if opportunity:
        results = results.filter(exam__opportunity=opportunity)
    if result_val:
        results = results.filter(result=result_val)

    units = Unit.objects.all()
    teachers = Teacher.objects.all()
    classrooms = Classroom.objects.all()
    students = Student.objects.all()
    exams = Exam.objects.all()
    opportunity_choices = Exam._meta.get_field("opportunity").choices
    result_choices = StudentExamResult._meta.get_field("result").choices
    serial_number = request.GET.get("serial_number")
    if serial_number:
        results = results.filter(exam__serial_number=serial_number)

    context = {
        "results": results,
        "units": units,
        "teachers": teachers,
        "classrooms": classrooms,
        "students": students,
        "exams": exams,
        "opportunity_choices": opportunity_choices,
        "result_choices": result_choices,
        "selected_unit": unit_id,
        "selected_teacher": teacher_id,
        "selected_classroom": classroom_id,
        "selected_student": student_id,
        "selected_exam": exam_id,
        "selected_opportunity": opportunity,
        "selected_result": result_val,
        "selected_serial": serial_number,
    }
    return render(request, "core/student_exam_result_list.html", context)


from .models import Classroom


@login_required
def select_classroom_for_results(request):
    classrooms = Classroom.objects.all()
    if request.method == "POST":
        classroom_id = request.POST.get("classroom_id")
        if classroom_id:
            return redirect(
                "create_student_exam_results_bulk", classroom_id=classroom_id
            )
    return render(
        request, "core/select_classroom_for_results.html", {"classrooms": classrooms}
    )
from .models import Student, Exam, StudentExamResult
from .forms import StudentExamResultForm
from django.shortcuts import get_object_or_404


from django.shortcuts import render, get_object_or_404, redirect
from .models import Classroom, Student, Exam, StudentExamResult


from django.shortcuts import render, get_object_or_404, redirect
from .models import Classroom, Exam, Student, Attendance, StudentExamResult


@login_required
def create_student_exam_results_bulk(request, classroom_id):
    classroom = get_object_or_404(Classroom, pk=classroom_id)
    exams = Exam.objects.filter(classroom=classroom, is_closed=False)

    result_choices = StudentExamResult._meta.get_field("result").choices
    errors = []

    exam_obj = None
    exam_date = None
    absent_students = set()
    students = classroom.students.all()  # سنعدل حسب الفرصة لاحقاً

    if request.method == "POST":
        exam_id = request.POST.get("exam")

        # استخراج كائن الامتحان وتاريخه ومنه نوع الفرصة
        try:
            exam_obj = Exam.objects.get(pk=exam_id)
            exam_date = exam_obj.date
            opportunity = exam_obj.opportunity  # الآن الفرصة من الامتحان نفسه!
        except Exam.DoesNotExist:
            exam_obj = None
            exam_date = None
            opportunity = None

        # ------ ترشيح الطلاب حسب نوع الفرصة ------
        # في حال الفرصة الثانية:
        if exam_obj.opportunity == "second":
            # ابحث عن آخر امتحان فرصة أولى لنفس الوحدة والفصل ونوع الامتحان
            # للفرصة الثانية
            first_exam = Exam.objects.filter(
                unit=exam_obj.unit,
                classroom=exam_obj.classroom,
                serial_number=exam_obj.serial_number,
                opportunity="first"
            ).order_by('-date').first()


            if first_exam:
                # الطلاب غير "جدير" أو "غائب" في الامتحان الأول فقط
                # للفرصة الثانية
                failed_first_ids = StudentExamResult.objects.filter(
                    exam=first_exam,
                    result__in=["not_competent", "absent"]
                ).values_list("student_id", flat=True)
                students = students.filter(id__in=failed_first_ids)

            else:
                students = students.none()

        if exam_obj.opportunity == "remedial":
            # ابحث عن امتحان الفرصة الثانية لنفس الوحدة والفصل ونوع الامتحان
            # للبرنامج العلاجي
            second_exam = Exam.objects.filter(
                unit=exam_obj.unit,
                classroom=exam_obj.classroom,
                serial_number=exam_obj.serial_number,
                opportunity="second"
            ).order_by('-date').first()


            if second_exam:
                # استخرج الطلاب الذين لم ينجحوا أو غابوا في الفرصة الثانية فقط!
                failed_second_ids = StudentExamResult.objects.filter(
                    exam=second_exam,
                    result__in=["not_competent", "absent"]
                ).values_list("student_id", flat=True)
                students = students.filter(id__in=failed_second_ids)
            else:
                students = students.none()

        # استخراج الطلاب الغائبين في هذا اليوم
        absent_students = set(
            Attendance.objects.filter(
                classroom=classroom, date=exam_date, status="absent"
            ).values_list("student_id", flat=True)
        )

        for student in students:
            # إذا الطالب غائب في هذا اليوم ... النتيجة "غائب" تلقائياً
            if student.id in absent_students:
                result_value = "absent"
            else:
                result_value = request.POST.get(f"result_{student.id}")

            if result_value:
                exists = StudentExamResult.objects.filter(
                    student=student, exam=exam_obj
                ).exists()
                if exists:
                    errors.append(
                        f"الطالب: {student.name} لديه نتيجة مسجلة لنفس الامتحان."
                    )
                else:
                    StudentExamResult.objects.create(
                        student=student,
                        exam=exam_obj,
                        result=result_value,
                        date=exam_date,
                    )

        if errors:
            return render(
                request,
                "core/create_student_exam_results_bulk.html",
                {
                    "classroom": classroom,
                    "students": students,
                    "exams": exams,
                    "result_choices": result_choices,
                    "absent_students": absent_students,
                    "errors": errors,
                    "exam_selected": exam_obj,
                },
            )
        if exam_obj and exam_obj.opportunity == "remedial":
            exam_obj.is_closed = True
            exam_obj.save()

        return redirect("student_exam_result_list")

    # تجهيز الطلاب الغائبين للعرض في الجدول لو الدخول GET
    else:
        exam_id = request.GET.get("exam")
        exam_obj = None
        opportunity = None
        if exam_id:
            try:
                exam_obj = Exam.objects.get(pk=exam_id)
                exam_date = exam_obj.date
                opportunity = exam_obj.opportunity
            except Exam.DoesNotExist:
                exam_obj = None
                exam_date = None
                opportunity = None

            absent_students = set(
                Attendance.objects.filter(
                    classroom=classroom, date=exam_date, status="absent"
                ).values_list("student_id", flat=True)
            )

            # ------ ترشيح الطلاب للعرض فقط ------
            if opportunity == "second" and exam_obj:
                first_exam = (
                    Exam.objects.filter(
                        unit=exam_obj.unit, classroom=classroom, opportunity="first"
                    )
                    .order_by("-date")
                    .first()
                )
                if first_exam:
                    failed_first = StudentExamResult.objects.filter(
                        exam=first_exam,
                        result__in=["not_competent", "absent"],
                    ).values_list("student_id", flat=True)
                    students = students.filter(id__in=failed_first)
                else:
                    students = students.none()

            elif opportunity == "remedial" and exam_obj:
                second_exam = (
                    Exam.objects.filter(
                        unit=exam_obj.unit, classroom=classroom, opportunity="second"
                    )
                    .order_by("-date")
                    .first()
                )
                if second_exam:
                    failed_second = StudentExamResult.objects.filter(
                        exam=second_exam,
                        result__in=["not_competent", "absent"],
                    ).values_list("student_id", flat=True)
                    students = students.filter(id__in=failed_second)
                else:
                    students = students.none()
            # ----------------------------------

    return render(
        request,
        "core/create_student_exam_results_bulk.html",
        {
            "classroom": classroom,
            "students": students,
            "exams": exams,
            "result_choices": result_choices,
            "absent_students": absent_students,
            "exam_selected": exam_obj,
        },
    )


from django.shortcuts import render, get_object_or_404, redirect
from .models import Classroom, StudentExamResult, Exam, Student
@login_required
def edit_student_exam_results_bulk(request, classroom_id, exam_id, opportunity):
    classroom = get_object_or_404(Classroom, pk=classroom_id)
    exam = get_object_or_404(Exam, pk=exam_id)
    students = classroom.students.all()
    opportunity_choices = StudentExamResult._meta.get_field("opportunity").choices
    result_choices = StudentExamResult._meta.get_field("result").choices
    exam_date = exam.date

    # اجمع نتائج الطلاب الحالية لهذا الامتحان والفرصة
    results_qs = StudentExamResult.objects.filter(
        exam=exam, opportunity=opportunity, student__in=students
    )
    results_dict = {result.student_id: result for result in results_qs}

    # اجلب الطلاب الغائبين بنفس تاريخ الامتحان
    absent_students = set(
        Attendance.objects.filter(
            classroom=classroom, date=exam_date, status="absent"
        ).values_list("student_id", flat=True)
    )

    errors = []
    if request.method == "POST":
        for student in students:
            if student.id in absent_students:
                result_value = "absent"
            else:
                result_value = request.POST.get(f"result_{student.id}")

            obj = results_dict.get(student.id)
            if obj and result_value:
                if obj.result != result_value:
                    obj.result = result_value
                    obj.save()
            elif not obj and result_value:
                StudentExamResult.objects.create(
                    student=student,
                    exam=exam,
                    opportunity=opportunity,
                    result=result_value,
                    date=exam.date,
                )

        return redirect("student_exam_result_list")

    return render(
        request,
        "core/edit_student_exam_results_bulk.html",
        {
            "classroom": classroom,
            "students": students,
            "exam": exam,
            "opportunity_display": dict(opportunity_choices).get(opportunity, ""),
            "result_choices": result_choices,
            "results_dict": results_dict,
            "absent_students": absent_students,
        },
    )


from .forms import TeacherForm


@login_required
def create_teacher(request):
    error = None
    if request.method == "POST":
        form = TeacherForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data["name"]
            if Teacher.objects.filter(name=name).exists():
                error = "المدرس بهذا الاسم موجود بالفعل!"
            else:
                form.save()
                return redirect("teacher_list")
    else:
        form = TeacherForm()
    return render(request, "core/create_teacher.html", {"form": form, "error": error})


from .models import Teacher

@login_required
def teacher_list(request):
    teachers = Teacher.objects.prefetch_related("units__classrooms")
    # أضف عدد الفصول لكل مدرس
    for t in teachers:
        t.classroom_count = sum([u.classrooms.count() for u in t.units.all()])
    return render(request, "core/teacher_list.html", {"teachers": teachers})


from django.shortcuts import render, get_object_or_404, redirect
from .models import Classroom, Student, Attendance
@login_required
def edit_teacher(request, teacher_id):
    teacher = get_object_or_404(Teacher, pk=teacher_id)
    # عرض/تحديث بيانات المدرس
    if request.method == "POST":
        form = TeacherForm(request.POST, instance=teacher)
        if form.is_valid():
            form.save()
            return redirect("teacher_list")
    else:
        form = TeacherForm(instance=teacher)
    return render(request, "core/edit_teacher.html", {"form": form, "teacher": teacher})
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .models import Teacher


@login_required
def delete_teacher(request, teacher_id):
    teacher = get_object_or_404(Teacher, pk=teacher_id)
    exams_count = teacher.exam_set.count()
    error = None
    if request.method == "POST":
        if exams_count > 0:
            error = "لا يمكن حذف المدرس لأنه مرتبط بامتحانات."
        else:
            teacher.delete()
            return redirect("teacher_list")
    return render(
        request,
        "core/confirm_delete.html",
        {"object": teacher, "object_type": "مدرس", "error": error},
    )


def select_classroom_for_attendance(request):
    classrooms = Classroom.objects.all()
    if request.method == "POST":
        classroom_id = request.POST.get("classroom_id")
        if classroom_id:
            return redirect("attendance_bulk", classroom_id=classroom_id)
    return render(
        request, "core/select_classroom_for_attendance.html", {"classrooms": classrooms}
    )


@login_required
def attendance_bulk(request, classroom_id):
    classroom = get_object_or_404(Classroom, pk=classroom_id)
    students = classroom.students.all()
    errors = []
    ATTENDANCE_STATUS = Attendance._meta.get_field("status").choices

    if request.method == "POST":
        date = request.POST.get("date")
        if not date:
            errors.append("يجب إدخال تاريخ الحضور.")
        else:
            for student in students:
                status_value = request.POST.get(f"status_{student.id}")
                if status_value:
                    # منع التكرار في نفس اليوم
                    exists = Attendance.objects.filter(
                        student=student,
                        classroom=classroom,
                        date=date,
                    ).exists()
                    if exists:
                        errors.append(
                            f"الطالب {student.name} لديه سجل حضور في هذا اليوم بالفعل."
                        )
                    else:
                        Attendance.objects.create(
                            student=student,
                            classroom=classroom,
                            date=date,
                            status=status_value,
                        )
            if errors:
                return render(
                    request,
                    "core/attendance_bulk.html",
                    {
                        "classroom": classroom,
                        "students": students,
                        "errors": errors,
                        "ATTENDANCE_STATUS": ATTENDANCE_STATUS,
                    },
                )
            return redirect("attendance_list")
    return render(
        request,
        "core/attendance_bulk.html",
        {
            "classroom": classroom,
            "students": students,
            "ATTENDANCE_STATUS": ATTENDANCE_STATUS,
        },
    )
from .models import Attendance


@login_required
def attendance_list(request):
    attendances = Attendance.objects.select_related("student", "classroom").order_by(
        "-date"
    )
    return render(request, "core/attendance_list.html", {"attendances": attendances})
from django.http import JsonResponse


from django.http import JsonResponse
from .models import Exam, Attendance


@login_required
def get_absent_students(request):
    exam_id = request.GET.get("exam_id")
    try:
        exam = Exam.objects.get(pk=exam_id)
        classroom = exam.classroom
        exam_date = exam.date
        absent_students = list(
            Attendance.objects.filter(
                classroom=classroom, date=exam_date, status="absent"
            ).values_list("student_id", flat=True)
        )
    except:
        absent_students = []
    return JsonResponse({"absent_students": absent_students})
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect
from .models import Student


@login_required
def delete_student(request, student_id):
    student = get_object_or_404(Student, pk=student_id)
    results_count = student.studentexamresult_set.count()
    error = None
    if request.method == "POST":
        if results_count > 0:
            error = "لا يمكن حذف الطالب لأنه له نتائج امتحان مسجلة!"
        else:
            student.delete()
            return redirect("student_list")
    return render(
        request,
        "core/confirm_delete.html",
        {"object": student, "object_type": "طالب", "error": error},
    )


from .models import Exam


@login_required
def delete_exam(request, exam_id):
    exam = get_object_or_404(Exam, pk=exam_id)
    if request.method == "POST":
        exam.delete()
        return redirect("exam_list")
    return render(
        request, "core/confirm_delete.html", {"object": exam, "object_type": "امتحان"}
    )
from .models import StudentExamResult


@login_required
def delete_student_exam_result(request, result_id):
    result = get_object_or_404(StudentExamResult, pk=result_id)
    if request.method == "POST":
        result.delete()
        return redirect("student_exam_result_list")
    return render(
        request,
        "core/confirm_delete.html",
        {"object": result, "object_type": "نتيجة امتحان"},
    )
from django.http import JsonResponse
from .models import Unit


from django.http import JsonResponse


@login_required
def get_unit_related(request):
    from .models import Unit

    unit_id = request.GET.get("unit_id")
    try:
        unit = Unit.objects.get(pk=unit_id)
        teachers = list(unit.teachers.values("id", "name"))
        classrooms = list(unit.classrooms.values("id", "name", "year"))
    except Unit.DoesNotExist:
        teachers = []
        classrooms = []
    return JsonResponse({"teachers": teachers, "classrooms": classrooms})
from django.http import JsonResponse


@login_required
def get_eligible_students(request):
    exam_id = request.GET.get("exam_id")
    try:
        exam_obj = Exam.objects.get(pk=exam_id)
        students = exam_obj.classroom.students.all()
        eligible_ids = [s.id for s in students]

        # فلترة حسب نوع الفرصة
        if exam_obj.opportunity == "second":
            first_exam = Exam.objects.filter(
                    unit=exam_obj.unit,
                    classroom=exam_obj.classroom,
                    serial_number=exam_obj.serial_number,
                    opportunity="first"
                ).order_by('-date').first()

            
            if first_exam:
                eligible_ids = list(
                    StudentExamResult.objects.filter(
                        exam=first_exam, result__in=["not_competent", "absent"]
                    ).values_list("student_id", flat=True)
                )
            else:
                eligible_ids = []

        elif exam_obj.opportunity == "remedial":

            
            second_exam = Exam.objects.filter(
                unit=exam_obj.unit,
                classroom=exam_obj.classroom,
                serial_number=exam_obj.serial_number,  # أضف هذا السطر
                opportunity="second"
            ).order_by('-date').first()


            if second_exam:
                eligible_ids = list(
                    StudentExamResult.objects.filter(
                        exam=second_exam, result__in=["not_competent", "absent"]
                    ).values_list("student_id", flat=True)
                )
            else:
                eligible_ids = []
        print("eligible_ids remedial:", eligible_ids)

        students = Student.objects.filter(id__in=eligible_ids)
        # أرجع معهم بيانات الاسم والكود:
        data = [{"id": s.id, "name": s.name, "code": s.code} for s in students]
        return JsonResponse({"students": data})
    except Exam.DoesNotExist:
        return JsonResponse({"students": []})

from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required


@login_required
def close_exam(request, exam_id):
    exam = get_object_or_404(Exam, pk=exam_id)
    exam.is_closed = True
    exam.save()
    # يمكنك إعادة التوجيه لأي صفحة بعد الإغلاق:
    return redirect("exam_list")  # غير اسم الصفحة حسب مشروعك


@login_required
def eligible_second_opportunity_report(request):
    units = Unit.objects.all()
    classrooms = Classroom.objects.all()

    unit_id = request.GET.get("unit")
    classroom_id = request.GET.get("classroom")
    exams = []
    results_by_exam = {}

    if unit_id and classroom_id:
        exams = Exam.objects.filter(
            unit_id=unit_id, classroom_id=classroom_id, opportunity="first"
        ).order_by("serial_number", "date")
        for exam in exams:
            # استخرج ids لكل الطلاب المستحقين بلا تكرار
            eligible_ids = StudentExamResult.objects.filter(
                exam=exam, result__in=["not_competent", "absent"]
            ).values_list("student_id", flat=True)
            unique_ids = set(eligible_ids)
            results_by_exam[exam] = Student.objects.filter(id__in=unique_ids)

    context = {
        "units": units,
        "classrooms": classrooms,
        "exams": exams,
        "results_by_exam": results_by_exam,
        "selected_unit": unit_id,
        "selected_classroom": classroom_id,
    }
    return render(request, "core/eligible_second_opportunity_report.html", context)


@login_required
def eligible_remedial_per_exam_report(request):
    units = Unit.objects.all()
    classrooms = Classroom.objects.all()
    unit_id = request.GET.get("unit")
    classroom_id = request.GET.get("classroom")

    exams = []
    results_by_exam = {}

    if unit_id and classroom_id:
        # جميع امتحانات الفرصة الثانية في هذا الفصل والوحدة
        exams = Exam.objects.filter(
            unit_id=unit_id, classroom_id=classroom_id, opportunity="second"
        ).order_by("serial_number", "date")

        for exam in exams:
            # الطلاب غير جدير أو غائب في الفرصة الثانية (بدون تكرار)
            eligible_ids = StudentExamResult.objects.filter(
                exam__unit_id=unit_id,
                exam__classroom_id=classroom_id,
                exam__serial_number=exam.serial_number,
                exam__opportunity="second",
                result__in=["not_competent", "absent"],
            ).values_list("student_id", flat=True)

            # استبعاد من دخل البرنامج العلاجي بالفعل بنفس الامتحان/سريال
            remedial_exam = Exam.objects.filter(
                unit_id=unit_id,
                classroom_id=classroom_id,
                serial_number=exam.serial_number,
                opportunity="remedial",
            ).first()
            excluded_ids = set()
            if remedial_exam:
                remedial_students = StudentExamResult.objects.filter(
                    exam=remedial_exam
                ).values_list("student_id", flat=True)
                excluded_ids.update(remedial_students)
            final_ids = [sid for sid in set(eligible_ids) if sid not in excluded_ids]
            results_by_exam[exam] = Student.objects.filter(id__in=final_ids)

    context = {
        "units": units,
        "classrooms": classrooms,
        "exams": exams,
        "results_by_exam": results_by_exam,
        "selected_unit": unit_id,
        "selected_classroom": classroom_id,
    }
    return render(request, "core/eligible_remedial_per_exam_report.html", context)


@login_required
def passed_second_opportunity_per_exam_report(request):
    units = Unit.objects.all()
    classrooms = Classroom.objects.all()
    unit_id = request.GET.get("unit")
    classroom_id = request.GET.get("classroom")

    exams = []
    results_by_exam = {}

    if unit_id and classroom_id:
        # جميع امتحانات الفرصة الثانية في هذا الفصل والوحدة
        exams = Exam.objects.filter(
            unit_id=unit_id,
            classroom_id=classroom_id,
            opportunity="second"
        ).order_by("serial_number", "date")

        for exam in exams:
            # الطلاب الذين نتيجتهم "جدير" في الفرصة الثانية بنفس الامتحان/سريال
            passed_ids = StudentExamResult.objects.filter(
                exam__unit_id=unit_id,
                exam__classroom_id=classroom_id,
                exam__serial_number=exam.serial_number,
                exam__opportunity="second",
                result="competent"
            ).values_list("student_id", flat=True)

            # منع التكرار
            results_by_exam[exam] = Student.objects.filter(id__in=set(passed_ids))

    context = {
        "units": units,
        "classrooms": classrooms,
        "exams": exams,
        "results_by_exam": results_by_exam,
        "selected_unit": unit_id,
        "selected_classroom": classroom_id,
    }
    return render(request, "core/passed_second_opportunity_per_exam_report.html", context)
