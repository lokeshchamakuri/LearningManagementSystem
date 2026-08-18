from django.db import models

# Create your models here.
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