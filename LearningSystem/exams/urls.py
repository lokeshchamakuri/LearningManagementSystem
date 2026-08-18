from django.urls import path
from . import views

urlpatterns = [

    path("create-assignment/", views.create_assignment, name="create_assignment"),

    path("create-exam/", views.create_exam, name="create_exam"),

    path("view-assignments/", views.view_assignments, name="view_assignments"),

    path("view-exams/", views.view_exams, name="view_exams"),

    path("grading-hub/",views.grading_hub, name="grading_hub"),

    path("calendar/", views.calendar, name="calendar"),

    path("student_exams/", views.student_exams, name="student_exams"),

    path("student_assignments/", views.student_assignments, name="student_assignments"),

    path("student_results/", views.student_results, name="student_results"),
]