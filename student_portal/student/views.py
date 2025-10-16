from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .forms import StudentForm
from .models import Student
from django.contrib import messages

def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Student details saved successfully.")
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'student/student_form.html', {'form': form})

def student_list(request):
    students = Student.objects.all().order_by('-created_at')
    return render(request,'student/student_list.html', {'students': students})