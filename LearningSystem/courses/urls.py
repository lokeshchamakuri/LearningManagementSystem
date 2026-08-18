from django.urls import path
from . import views
urlpatterns = [

    path("add-course/", views.add_course, name="add_course"),

    path("view-courses/", views.view_courses, name="view_courses"),

    path("upload-material/", views.upload_material, name="upload_material"),

    path('student-materials/', views.student_materials, name='student_materials'),

    path('my_courses/', views.my_courses, name='my_courses'),

    path('feature/',views.features, name='features'),
]