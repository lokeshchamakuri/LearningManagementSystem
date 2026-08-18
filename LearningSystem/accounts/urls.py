from django.urls import path
from . import views


urlpatterns = [

    path('', views.home, name='home'),

    path('login/', views.login, name='login'),

    path('register/', views.register, name='register'),

    path('about/', views.about, name='about'),

    path('contact/', views.contact, name='contact'),

    path('student/', views.student_dashboard, name='student_dashboard'),

    path('teacher/', views.teacher_dashboard, name='teacher_dashboard'),

    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),

    path('logout/', views.logout, name='logout'),

    path('view_students/', views.view_students, name='view_students'),

    path('my_profile/', views.my_profile, name='my_profile'),
]