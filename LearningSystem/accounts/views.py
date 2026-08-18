import bcrypt
from django.shortcuts import render, redirect
from .models import Accounts, Courses, Exams

def home(request):
    user = None
    if "user_id" in request.session:
        user_id = request.session.get("user_id")
        try:
            user = Accounts.objects.get(account_id=user_id)
        except Accounts.DoesNotExist:
            request.session.flush()
    return render(request, "home.html", {"user": user})

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def register(request):
    if request.method == "POST":
        role = request.POST.get("role")
        student_id = None
        instructor_id = None
        qualification = None
        experience = None

        if role == "student":
            last_student = Accounts.objects.filter(student_id__isnull=False).order_by("-student_id").first()
            if last_student and last_student.student_id:
                number = int(last_student.student_id[3:]) + 1
            else:
                number = 1
            student_id = f"STD{number:07d}"

        elif role == "instructor":
            last_instructor = Accounts.objects.filter(instructor_id__isnull=False).order_by("-instructor_id").first()
            if last_instructor and last_instructor.instructor_id:
                number = int(last_instructor.instructor_id[3:]) + 1
            else:
                number = 1
            instructor_id = f"INS{number:07d}"
            qualification = request.POST.get("qualification")
            exp = request.POST.get("experience")
            if exp:
                experience = int(exp)

        password = request.POST.get("password")
        hashed_password = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

        Accounts.objects.create(
            role=role,
            username=request.POST.get("username"),
            password=hashed_password,
            firstname=request.POST.get("firstname"),
            lastname=request.POST.get("lastname"),
            email=request.POST.get("email"),
            phone_number=request.POST.get("phone_number"),
            gender=request.POST.get("gender"),
            student_id=student_id,
            instructor_id=instructor_id,
            qualification=qualification,
            experience=experience,
            account_status="Active"
        )
        return redirect("login")

    return render(request, "register.html")

def login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        try:
            user = Accounts.objects.get(username=username)

            if bcrypt.checkpw(password.encode('utf-8'), user.password.encode('utf-8')):
                # Establish Session
                request.session["user_id"] = user.account_id
                request.session["username"] = user.username
                request.session["role"] = user.role

                # Role-Based Redirection
                if user.role == "student":
                    return redirect("student_dashboard")
                elif user.role == "instructor":
                    return redirect("teacher_dashboard")
                elif user.role == "admin":
                    return redirect("admin_dashboard")
                else:
                    return redirect("home")
            else:
                return render(request, "login.html", {"message": "Invalid Password"})
        except Accounts.DoesNotExist:
            return render(request, "login.html", {"message": "Invalid Username"})

    return render(request, "login.html")

def student_dashboard(request):
    if request.session.get("role") != "student":
        return redirect("login")

    user_id = request.session.get("user_id")
    user = Accounts.objects.get(account_id=user_id)

    return render(request, "student_dashboard.html", {
        "username": user.firstname,
        "student_id": user.student_id
    })

def teacher_dashboard(request):
    if request.session.get("role") != "instructor":
        return redirect("login")

    user_id = request.session.get("user_id")
    user = Accounts.objects.get(account_id=user_id)

    return render(request, "teacher_dashboard.html", {
        "username": user.username,
        "instructor_id": user.instructor_id
    })

def admin_dashboard(request):
    if request.session.get("role") != "admin":
        return redirect("login")

    # Metrics for Admin Dashboard
    total_students = Accounts.objects.filter(role="student").count()
    total_instructors = Accounts.objects.filter(role="instructor").count()
    total_courses = Courses.objects.count()

    context = {
        "total_students": total_students,
        "total_instructors": total_instructors,
        "total_courses": total_courses
    }
    return render(request, "admin_dashboard.html", context)

def logout(request):
    request.session.flush()
    return redirect("login")

def view_students(request):
    if request.session.get("role") not in ["admin", "instructor"]:
        return redirect("login")

    students = Accounts.objects.filter(role="student")
    return render(request, "view_students.html", {"students": students})

def my_profile(request):
    if "user_id" not in request.session:
        return redirect("login")

    role = request.session.get("role")
    if role == "student":
        return redirect("student_dashboard")
    elif role == "instructor":
        return redirect("teacher_dashboard")
    elif role == "admin":
        return redirect("admin_dashboard")

    return redirect("home")

