from django import forms
from .models import Student
from django.core.exceptions import ValidationError

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['student_class', 'full_name', 'college', 'email', 'enrollment_number', 'mobile_number', 'certificate']

    def clean_certificate(self):
        file = self.cleaned_data.get('certificate', False)
        if file:
            # file type check (pdf, jpeg, png)
            valid_mime = ['application/pdf', 'image/jpeg', 'image/png']
            if hasattr(file, 'content_type') and file.content_type not in valid_mime:
                raise ValidationError("Certificate must be PDF, JPG, or PNG.")
            # file size limit 5MB
            if file.size > 5*1024*1024:
                raise ValidationError("File too large ( > 13MB ).")
        return file