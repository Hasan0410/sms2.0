from django.test import TestCase
from django.core.exceptions import ValidationError

from .models import Student, Teacher, Course, Enrollment, Grade
from .forms import CourseForm, EnrollmentForm, GradeForm


class GradeModelTests(TestCase):
    def setUp(self):
        self.teacher = Teacher.objects.create(
            name='Jane Smith',
            subject='Mathematics',
            email='jane.smith@example.com',
            joining_date='2024-01-10'
        )
        self.student = Student.objects.create(
            name='Ali Khan',
            roll_no='2024-001',
            email='ali.khan@example.com',
            phone='+92 300 1234567'
        )
        self.course = Course.objects.create(
            title='Algebra I',
            code='MATH101',
            teacher=self.teacher
        )
        self.enrollment = Enrollment.objects.create(
            student=self.student,
            course=self.course
        )

    def test_grade_auto_calculation_for_a(self):
        grade = Grade.objects.create(enrollment=self.enrollment, marks=90, remarks='Excellent work')
        self.assertEqual(grade.grade, 'A')

    def test_grade_auto_calculation_for_f(self):
        grade = Grade.objects.create(enrollment=self.enrollment, marks=30, remarks='Needs improvement')
        self.assertEqual(grade.grade, 'F')

    def test_grade_marks_validation_fails_out_of_range(self):
        form = GradeForm(data={
            'enrollment': self.enrollment.pk,
            'marks': 150,
            'remarks': 'Invalid marks'
        })
        self.assertFalse(form.is_valid())
        self.assertIn('Marks must be between 0 and 100.', form.errors['__all__'])

    def test_grade_duplicate_enrollment_is_invalid(self):
        Grade.objects.create(enrollment=self.enrollment, marks=75, remarks='Good')
        form = GradeForm(data={
            'enrollment': self.enrollment.pk,
            'marks': 80,
            'remarks': 'Duplicate grade'
        })
        self.assertFalse(form.is_valid())
        self.assertIn('A grade already exists for this enrollment.', form.errors['__all__'])


class EnrollmentFormTests(TestCase):
    def setUp(self):
        self.teacher = Teacher.objects.create(
            name='Sara Ali',
            subject='Science',
            email='sara.ali@example.com',
            joining_date='2024-02-01'
        )
        self.student = Student.objects.create(
            name='Imran Raza',
            roll_no='2024-002',
            email='imran.raza@example.com',
            phone='+92 300 7654321'
        )
        self.course = Course.objects.create(
            title='Physics',
            code='PHY101',
            teacher=self.teacher
        )
        Enrollment.objects.create(student=self.student, course=self.course)

    def test_duplicate_enrollment_form_validation(self):
        form = EnrollmentForm(data={
            'student': self.student.pk,
            'course': self.course.pk
        })
        self.assertFalse(form.is_valid())
        self.assertIn('This student is already enrolled in the selected course.', form.errors['__all__'])


class CourseFormTests(TestCase):
    def test_course_code_is_normalized_and_validated(self):
        form = CourseForm(data={
            'title': 'Chemistry',
            'code': ' chem101 ',
            'teacher': None
        })
        self.assertTrue(form.is_valid())
        course = form.save()
        self.assertEqual(course.code, 'CHEM101')

    def test_course_code_too_long_is_invalid(self):
        form = CourseForm(data={
            'title': 'Advanced Biology',
            'code': 'BIOLOGY12345',
            'teacher': None
        })
        self.assertFalse(form.is_valid())
        self.assertIn('Course code must be at most 10 characters.', form.errors['code'])
