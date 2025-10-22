from django.db import models


# Create your models here.
class StudentRegistration(models.Model):
    student_id = models.CharField(max_length=100)
    full_name = models.CharField(max_length=100)
    course = models.CharField(max_length=250)
    year_level = models.CharField(max_length=150)
   
    def __str__(self):
        return f"{self.full_name}"
   
