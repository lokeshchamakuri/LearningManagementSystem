# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Accounts(models.Model):
    account_id = models.AutoField(primary_key=True)
    role = models.CharField(max_length=10, blank=True, null=True)
    username = models.CharField(unique=True, max_length=50)
    password = models.CharField(max_length=100)
    firstname = models.CharField(max_length=60)
    lastname = models.CharField(max_length=100, blank=True, null=True)
    email = models.CharField(unique=True, max_length=100, blank=True, null=True)
    phone_number = models.CharField(max_length=15, blank=True, null=True)
    gender = models.CharField(max_length=10, blank=True, null=True)
    student_id = models.CharField(unique=True, max_length=20, blank=True, null=True)
    instructor_id = models.CharField(unique=True, max_length=20, blank=True, null=True)
    qualification = models.CharField(max_length=100, blank=True, null=True)
    experience = models.SmallIntegerField(blank=True, null=True)
    account_status = models.CharField(max_length=20, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'accounts'


class Courses(models.Model):
    course_id = models.AutoField(primary_key=True)
    account_id = models.IntegerField(blank=True, null=True)
    course_name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    duration = models.CharField(max_length=50, blank=True, null=True)
    enrollment_date = models.DateField(blank=True, null=True)
    module_name = models.CharField(max_length=100, blank=True, null=True)
    lesson_name = models.CharField(max_length=100, blank=True, null=True)
    study_material = models.CharField(max_length=255, blank=True, null=True)
    video_link = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'courses'


class Exams(models.Model):
    exam_id = models.AutoField(primary_key=True)
    account_id = models.IntegerField(blank=True, null=True)
    course_id = models.IntegerField(blank=True, null=True)
    exam_name = models.CharField(max_length=100, blank=True, null=True)
    assignment_title = models.CharField(max_length=100, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    assignment_document = models.CharField(max_length=255, blank=True, null=True)
    exam_date = models.DateField(blank=True, null=True)
    due_date = models.DateField(blank=True, null=True)
    duration = models.IntegerField(blank=True, null=True)
    total_marks = models.IntegerField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'exams'
