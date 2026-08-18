from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils import timezone
from .models import Courses


def add_course(request):
    if request.method == "POST":
        print("--- POST Request Received ---")  # Debug Line 1
        print("POST Data:", request.POST)  # Debug Line 2

        try:
            account_id_val = request.POST.get('account_id')
            account_id = int(account_id_val) if account_id_val and account_id_val.strip() else None

            enrollment_date = request.POST.get('enrollment_date') or None

            # Handle study material filename
            study_material_file = request.FILES.get('study_material')
            study_material_name = study_material_file.name if study_material_file else None

            # 2. Instantiate and Save Model
            new_course = Courses(
                course_name=request.POST.get('course_name'),
                account_id=account_id,
                description=request.POST.get('description'),
                duration=request.POST.get('duration'),
                enrollment_date=enrollment_date,
                module_name=request.POST.get('module_name'),
                lesson_name=request.POST.get('lesson_name'),
                video_link=request.POST.get('video_link'),
                study_material=study_material_name,
                created_at=timezone.now()
            )

            new_course.save()
            print(f"--- SUCCESS: Created Course ID {new_course.course_id} ---")

            messages.success(request, "Course successfully saved!")
            return redirect('add_course')  # Redirects to clear form on successful save

        except Exception as e:
            print("--- DATABASE ERROR ---:", str(e))  # Prints exact database error in terminal
            messages.error(request, f"Failed to save course: {str(e)}")

    return render(request, 'add_course.html')

def view_courses(request):
    return render(request, "view_courses.html")

def upload_material(request):
    return render(request, "upload_material.html")

def my_courses(request):
    return render(request,"my_courses.html")

def student_materials(request):
    return render(request,"student_materials.html")

def features(request):
    return render(request,"features.html")

