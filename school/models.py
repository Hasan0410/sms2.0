from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Student(models.Model):
    name = models.CharField(max_length=100)
    roll_no = models.CharField(max_length=20, unique=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']
        db_table = 'students'
        indexes = [
            models.Index(fields=['roll_no'], name='roll_no_idx'),
        ]

    def __str__(self):
        return f'{self.name} ({self.roll_no})'


class Teacher(models.Model):
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    joining_date = models.DateField()

    class Meta:
        ordering = ['name']
        db_table = 'teachers'

    def __str__(self):
        return self.name


class Course(models.Model):
    title = models.CharField(max_length=200)
    code = models.CharField(max_length=10, unique=True)
    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='courses'
    )
    students = models.ManyToManyField(
        Student,
        through='Enrollment',
        related_name='courses'
    )

    class Meta:
        ordering = ['code']
        db_table = 'courses'

    def __str__(self):
        return f'{self.code} - {self.title}'


class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    enrolled_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ['student', 'course']
        db_table = 'enrollments'

    def __str__(self):
        return f'{self.student.name} → {self.course.title}'


class Grade(models.Model):
    GRADE_CHOICES = [
        ('A', 'A - Excellent'),
        ('B', 'B - Good'),
        ('C', 'C - Average'),
        ('D', 'D - Below Average'),
        ('F', 'F - Fail'),
    ]
    enrollment = models.OneToOneField(Enrollment, on_delete=models.CASCADE, related_name='grade')
    marks = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)])
    grade = models.CharField(max_length=1, choices=GRADE_CHOICES, blank=True)
    remarks = models.TextField(blank=True)

    class Meta:
        db_table = 'grades'

    def save(self, *args, **kwargs):
        if self.marks >= 80:
            self.grade = 'A'
        elif self.marks >= 65:
            self.grade = 'B'
        elif self.marks >= 50:
            self.grade = 'C'
        elif self.marks >= 40:
            self.grade = 'D'
        else:
            self.grade = 'F'
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.enrollment.student.name} - {self.grade} ({self.marks})'
