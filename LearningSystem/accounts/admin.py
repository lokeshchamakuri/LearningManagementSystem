from django.contrib import admin
from .models import Accounts, Courses, Exams
import bcrypt


@admin.register(Accounts)
class AccountsAdmin(admin.ModelAdmin):
    # Columns displayed in the Django Admin list table
    list_display = (
        'account_id', 'username', 'role', 'firstname',
        'lastname', 'email', 'get_custom_id', 'account_status'
    )

    # Filter records on the right sidebar
    list_filter = ('role', 'account_status', 'gender')

    # Search box functionality
    search_fields = ('username', 'email', 'student_id', 'instructor_id', 'firstname', 'lastname')

    # Editable fields directly from the list view
    list_editable = ('account_status',)

    # Form layout when adding or editing an Account
    fieldsets = (
        ('Account Info', {
            'fields': ('username', 'password', 'role', 'account_status')
        }),
        ('Personal Details', {
            'fields': ('firstname', 'lastname', 'email', 'phone_number', 'gender')
        }),
        ('Student Specifics', {
            'fields': ('student_id',),
            'classes': ('collapse',),
        }),
        ('Instructor Specifics', {
            'fields': ('instructor_id', 'qualification', 'experience'),
            'classes': ('collapse',),
        }),
    )

    # Custom column displaying either Student ID or Instructor ID dynamically
    @admin.display(description='ID Code')
    def get_custom_id(self, obj):
        if obj.role == 'student':
            return obj.student_id or 'N/A'
        elif obj.role == 'instructor':
            return obj.instructor_id or 'N/A'
        return 'ADMIN'

    # Auto-hash raw password if edited/created inside Django Admin panel
    def save_model(self, request, obj, form, change):
        if 'password' in form.changed_data and not obj.password.startswith('$2b$'):
            hashed_pw = bcrypt.hashpw(obj.password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
            obj.password = hashed_pw
        super().save_model(request, obj, form, change)


@admin.register(Courses)
class CoursesAdmin(admin.ModelAdmin):
    list_display = ('course_id', 'course_name', 'account_id', 'duration', 'enrollment_date')
    search_fields = ('course_name', 'module_name', 'lesson_name')
    list_filter = ('enrollment_date',)


@admin.register(Exams)
class ExamsAdmin(admin.ModelAdmin):
    list_display = ('exam_id', 'exam_name', 'course_id', 'exam_date', 'due_date', 'total_marks')
    search_fields = ('exam_name', 'assignment_title')
    list_filter = ('exam_date', 'due_date')
