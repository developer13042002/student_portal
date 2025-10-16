from django.db import models

# Create your models here.
from django.db import models
from django.core.validators import RegexValidator

class Student(models.Model):
    CLASS_CHOICES = [
        ('FY', 'First Year'),
        ('SY', 'Second Year'),
        ('TY', 'Third Year'),
        ('BTech', 'B.Tech'),
        ('Diploma', 'Diploma'),
    ]

    student_class = models.CharField(max_length=20, choices=CLASS_CHOICES)
    full_name = models.CharField(max_length=150)
    college = models.CharField(max_length=200)
    email = models.EmailField()
    enrollment_number = models.CharField(max_length=50, unique=True)
    mobile_regex = RegexValidator(regex=r'^\+?\d{10,15}$',
                                  message="Phone number must be 10-15 digits, optional +")
    mobile_number = models.CharField(validators=[mobile_regex], max_length=16)
    certificate = models.FileField(upload_to='certificates/')
    created_at = models.DateTimeField(auto_now_add=True)

    def _str_(self):
        return f"{self.full_name} ({self.enrollment_number})"