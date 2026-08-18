from django.shortcuts import render, redirect

def create_assignment(request):
    return render (request, "create_assignment.html")
def create_exam(request):
    return render (request, "create_exam.html")
def view_assignments(request):
    return render (request, "view_assignment.html")
def view_exams(request):
    return render (request, "student_exams.html")
def grading_hub(request):
    return render (request, "grading_hub.html")
def calendar(request):
    return render (request, "calendar.html")
def student_exams(request):
    return render(request,"student_exams.html")
def student_assignments(request):
    return render(request,"student_assignments.html")
def student_results(request):
    return render (request, "student_results.html")



