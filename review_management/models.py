from django.db import models
from course_management.models import Course
from accounts.models import StudentProfile

# Create your models here.
class Review(models.Model):

    course=models.ForeignKey(Course,on_delete=models.CASCADE)

    student=models.ForeignKey(StudentProfile,on_delete=models.CASCADE)

    message=models.TextField()

    rating=models.IntegerField()

    def __str__(self):

        return self.message
