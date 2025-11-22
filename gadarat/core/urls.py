from django.urls import path
from .views import (
    home,
    classroom_list,
    create_classroom,
    edit_classroom,
    unit_list,
    create_unit,
    edit_unit,
    student_list,
    create_student,
    edit_student,
    exam_list,
    create_exam,
    student_exam_result_list,
    select_classroom_for_results,
    create_student_exam_results_bulk,
    teacher_list,
    create_teacher,
    student_exam_result_list,
    select_classroom_for_attendance,
    attendance_bulk,
    attendance_list,
    edit_exam,
    edit_student_exam_results_bulk,
    get_absent_students,
    get_eligible_students,
    close_exam,
    eligible_remedial_per_exam_report,
    passed_second_opportunity_per_exam_report,
)

urlpatterns = [
    path("", home, name="home"),  # الصفحة الرئيسية الرئيسية "/"
    path(
        "classrooms/", classroom_list, name="classroom_list"
    ),  # قائمة الفصول "/classrooms/"
    path(
        "create_classroom/", create_classroom, name="create_classroom"
    ),  # إضافة فصل جديد
    path("classroom/<int:pk>/edit/", edit_classroom, name="edit_classroom"),
    path("units/", unit_list, name="unit_list"),
    path("create_unit/", create_unit, name="create_unit"),
    path("unit/<int:pk>/edit/", edit_unit, name="edit_unit"),
    path("students/", student_list, name="student_list"),
    path("create_student/", create_student, name="create_student"),
    path("student/<int:pk>/edit/", edit_student, name="edit_student"),
    path(
        "passed-second-opportunity-per-exam-report/",
        passed_second_opportunity_per_exam_report,
        name="passed_second_opportunity_per_exam_report",
    ),
]
# تعديل فصل
urlpatterns += [
    path("exams/", exam_list, name="exam_list"),
    path("create_exam/", create_exam, name="create_exam"),
    path(
        "student_exam_results/",
        student_exam_result_list,
        name="student_exam_result_list",
    ),
    # path(
    #     "create_student_exam_result/",
    #     create_student_exam_result,
    #     name="create_student_exam_result",
    # ),
    path(
        "select_classroom_for_results/",
        select_classroom_for_results,
        name="select_classroom_for_results",
    ),
    path(
        "create_student_exam_results_bulk/<int:classroom_id>/",
        create_student_exam_results_bulk,
        name="create_student_exam_results_bulk",
    ),
    path(
        "ajax/get_eligible_students/",
        get_eligible_students,
        name="get_eligible_students",
    ),
    path("close_exam/<int:exam_id>/", close_exam, name="close_exam"),
]
from .views import create_teacher, teacher_list

urlpatterns += [
    path("teachers/", teacher_list, name="teacher_list"),
    path("create_teacher/", create_teacher, name="create_teacher"),
    path(
        "select_classroom_for_attendance/",
        select_classroom_for_attendance,
        name="select_classroom_for_attendance",
    ),
    path(
        "attendance_bulk/<int:classroom_id>/", attendance_bulk, name="attendance_bulk"
    ),
    path("attendance_list/", attendance_list, name="attendance_list"),
]
urlpatterns += [
    path("edit_exam/<int:pk>/", edit_exam, name="edit_exam"),
]
urlpatterns += [
    path(
        "edit_student_exam_results_bulk/<int:classroom_id>/<int:exam_id>/<str:opportunity>/",
        edit_student_exam_results_bulk,
        name="edit_student_exam_results_bulk",
    ),
    path("ajax/get_absent_students/", get_absent_students, name="get_absent_students"),
]
from django.contrib.auth import views as auth_views

urlpatterns += [
    path(
        "login/",
        auth_views.LoginView.as_view(template_name="core/login.html"),
        name="login",
    ),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
]
from . import views

urlpatterns += [
    path(
        "delete_student/<int:student_id>/", views.delete_student, name="delete_student"
    ),
    path("delete_exam/<int:exam_id>/", views.delete_exam, name="delete_exam"),
    path(
        "delete_student_exam_result/<int:result_id>/",
        views.delete_student_exam_result,
        name="delete_student_exam_result",
    ),
    path(
        "eligible-second-opportunity-report/",
        views.eligible_second_opportunity_report,
        name="eligible_second_opportunity_report",
    ),
    path(
        "eligible-remedial-per-exam-report/",
        eligible_remedial_per_exam_report,
        name="eligible_remedial_per_exam_report",
    ),
]
from . import views

urlpatterns += [
    path("edit_teacher/<int:teacher_id>/", views.edit_teacher, name="edit_teacher"),
    # بقية المسارات
]
from . import views

urlpatterns += [
    path(
        "delete_teacher/<int:teacher_id>/", views.delete_teacher, name="delete_teacher"
    ),
    path("ajax/get_unit_related/", views.get_unit_related, name="get_unit_related"),
]
urlpatterns += [
    path(
        "delete_classroom/<int:classroom_id>/",
        views.delete_classroom,
        name="delete_classroom",
    ),
    path("delete_unit/<int:unit_id>/", views.delete_unit, name="delete_unit"),
]
