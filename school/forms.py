from django import forms
from .models import Student, Teacher, Course, Enrollment, Grade


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name', 'roll_no', 'email', 'phone']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Full name'}),
            'roll_no': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. 2024-001'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'student@school.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+92 300 0000000'}),
        }

    def clean_roll_no(self):
        roll = self.cleaned_data['roll_no']
        if not roll[:4].isdigit():
            raise forms.ValidationError('Roll number must start with a year (e.g. 2024-001)')
        return roll


class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ['name', 'subject', 'email', 'joining_date']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'subject': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'joining_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['title', 'code', 'teacher']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'code': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g. CS101'}),
            'teacher': forms.Select(attrs={'class': 'form-control'}),
        }

    def clean_code(self):
        code = self.cleaned_data.get('code', '').upper().strip()
        if not code:
            raise forms.ValidationError('Course code is required.')
        if len(code) > 10:
            raise forms.ValidationError('Course code must be at most 10 characters.')
        return code


class EnrollmentForm(forms.ModelForm):
    class Meta:
        model = Enrollment
        fields = ['student', 'course']
        widgets = {
            'student': forms.Select(attrs={'class': 'form-control'}),
            'course': forms.Select(attrs={'class': 'form-control'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        student = cleaned_data.get('student')
        course = cleaned_data.get('course')
        if student and course:
            exists = Enrollment.objects.filter(student=student, course=course).exists()
            if exists:
                raise forms.ValidationError('This student is already enrolled in the selected course.')
        return cleaned_data


class GradeForm(forms.ModelForm):
    class Meta:
        model = Grade
        fields = ['enrollment', 'marks', 'remarks']
        widgets = {
            'enrollment': forms.Select(attrs={'class': 'form-control'}),
            'marks': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 100}),
            'remarks': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

    def clean(self):
        cleaned_data = super().clean()
        enrollment = cleaned_data.get('enrollment')
        marks = cleaned_data.get('marks')
        if enrollment and Grade.objects.filter(enrollment=enrollment).exists():
            raise forms.ValidationError('A grade already exists for this enrollment.')
        if marks is not None and (marks < 0 or marks > 100):
            raise forms.ValidationError('Marks must be between 0 and 100.')
        return cleaned_data
