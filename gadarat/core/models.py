from django.db import models


# موديل الفصل الدراسي
class Classroom(models.Model):
    name = models.CharField(max_length=100, verbose_name="اسم الفصل")
    year = models.CharField(max_length=10, verbose_name="السنة الدراسية")

    def __str__(self):
        return f"{self.name} ({self.year})"


class Teacher(models.Model):
    name = models.CharField(max_length=100, verbose_name="اسم المدرس")

    def __str__(self):
        return self.name


# موديل الوحدة
class Unit(models.Model):
    name = models.CharField(max_length=100, verbose_name="اسم الوحدة")
    classrooms = models.ManyToManyField(
        Classroom, related_name="units", verbose_name="الفصول"
    )
    teachers = models.ManyToManyField(
        Teacher, related_name="units", verbose_name="المدرسين",null=True
    )

    def __str__(self):
        return self.name


# موديل الطالب
class Student(models.Model):
    name = models.CharField(max_length=100, verbose_name="اسم الطالب", unique=True)
    code = models.CharField(
        max_length=20, unique=True, verbose_name="كود الطالب" )
    classroom = models.ForeignKey(
        Classroom,
        on_delete=models.CASCADE,
        related_name="students",
        verbose_name="الفصل",
    )

    def __str__(self):
        return f"{self.name} ({self.code})"


# أنواع الامتحان
EXAM_TYPES = (
    ("written", "امتحان تحريري"),
    ("observation", "بطاقة ملاحظة"),
    ("product", "دليل منتج"),
)

# فرص الامتحان
OPPORTUNITY_TYPES = (
    ("first", "فرصة أولى"),
    ("second", "فرصة ثانية"),
    ("remedial", "برنامج علاجي"),
)

# النتيجة
RESULTS = (
    ("competent", "جدير"),
    ("not_competent", "غير جدير"),
    ("absent", "غائب"),
)


EXAM_TYPES = (
    ("written", "امتحان تحريري"),
    ("observation", "بطاقة ملاحظة"),
    ("product", "دليل منتج"),
)


class Exam(models.Model):
    unit = models.ForeignKey(Unit, on_delete=models.CASCADE, verbose_name="الوحدة")
    exam_type = models.CharField(
        max_length=20, choices=EXAM_TYPES, verbose_name="نوع الامتحان"
    )
    teacher = models.ForeignKey(
        "Teacher",
        on_delete=models.CASCADE,
        verbose_name="المدرس",
        null=True,
        blank=True,
    )
    classroom = models.ForeignKey(
        "Classroom",
        on_delete=models.CASCADE,
        verbose_name="الفصل",
        null=True,
        blank=True,
    )
    date = models.DateField(verbose_name="تاريخ الامتحان", null=True, blank=True)
    opportunity = models.CharField(
        max_length=10, choices=OPPORTUNITY_TYPES, verbose_name="الفرصة"
    )
    is_closed = models.BooleanField(default=False, verbose_name="امتحان منتهي")

    serial_number = models.PositiveIntegerField(
        verbose_name="رقم الامتحان في الوحدة/الفصل"
    )  # مهم هنا!
    # الجديد

    def __str__(self):
        return f"{self.unit} - {self.classroom} - {self.get_opportunity_display()} - {self.serial_number or ''}"
    def save(self, *args, **kwargs):
        if self.serial_number is None:
            same_exams_count = Exam.objects.filter(
                unit=self.unit,
                classroom=self.classroom
            ).count()
            self.serial_number = same_exams_count + 1
        super().save(*args, **kwargs)


# موديل نتيجة امتحان الطالب، لأن هناك عدة فرص لكل امتحان ولكل طالب
OPPORTUNITY_TYPES = (
    ("first", "فرصة أولى"),
    ("second", "فرصة ثانية"),
    ("remedial", "برنامج علاجي"),
)

RESULTS = (
    ("competent", "جدير"),
    ("not_competent", "غير جدير"),
    ("absent", "غائب"),
)


class StudentExamResult(models.Model):
    student = models.ForeignKey(
        Student, on_delete=models.CASCADE, verbose_name="الطالب"
    )
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, verbose_name="الامتحان")
   
    result = models.CharField(max_length=15, choices=RESULTS, verbose_name="النتيجة")
    date = models.DateField(verbose_name="تاريخ الامتحان", null=True, blank=True)

    def __str__(self):
        return f"{self.student} - {self.exam} - {self.get_opportunity_display()}: {self.get_result_display()}"


# موديل الحضور
ATTENDANCE_STATUS = (
    ("present", "حاضر"),
    ("absent", "غائب"),
)


class Attendance(models.Model):
    student = models.ForeignKey(
        Student, on_delete=models.CASCADE, verbose_name="الطالب"
    )
    classroom = models.ForeignKey(
        Classroom, on_delete=models.CASCADE, verbose_name="الفصل"
    )
    date = models.DateField(verbose_name="تاريخ الحضور", null=True, blank=True)
    status = models.CharField(
        max_length=10, choices=ATTENDANCE_STATUS, verbose_name="حالة الحضور"
    )

    def __str__(self):
        return f"{self.student} - {self.classroom} - {self.date} - {self.get_status_display()}"
