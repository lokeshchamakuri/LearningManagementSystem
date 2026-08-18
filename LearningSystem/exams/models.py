from django.db import models

# Create your models here.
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
