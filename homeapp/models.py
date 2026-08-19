import uuid
from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    password = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Course(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    rating = models.IntegerField(default=5)
    image = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name
class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrolled_on = models.DateTimeField(auto_now_add=True)
    progress = models.IntegerField(default=0)
    certificate_id = models.CharField(
        max_length=30,
        unique=True,
        blank=True,
        null=True
    )

    def save(self, *args, **kwargs):

        if self.progress == 100 and not self.certificate_id:
            self.certificate_id = f"SB-{uuid.uuid4().hex[:10].upper()}"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student.name} - {self.course.name}"