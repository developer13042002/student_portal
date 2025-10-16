from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'enrollment_number', 'student_class', 'college', 'mobile_number', 'email', 'created_at')
    search_fields = ('full_name', 'enrollment_number', 'college')
    list_filter = ('student_class','college')