import json
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db import transaction
from django.db.models import Avg, Count, Max, Min
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.http import JsonResponse

from .models import Student, Teacher, Course, Enrollment, Grade
from .forms import StudentForm, TeacherForm, CourseForm, EnrollmentForm, GradeForm


# ─── Dashboard ───────────────────────────────────────────────────────────────

def dashboard(request):
    total_students = Student.objects.count()
    total_teachers = Teacher.objects.count()
    total_courses = Course.objects.count()
    total_enrollments = Enrollment.objects.filter(is_active=True).count()

    # Grade distribution for chart
    grade_counts = {}
    for letter in ['A', 'B', 'C', 'D', 'F']:
        grade_counts[letter] = Grade.objects.filter(grade=letter).count()

    avg_marks = Grade.objects.aggregate(avg=Avg('marks'))['avg']
    top_students = Grade.objects.select_related(
        'enrollment__student'
    ).order_by('-marks')[:5]

    recent_students = Student.objects.order_by('-created_at')[:5]

    context = {
        'total_students': total_students,
        'total_teachers': total_teachers,
        'total_courses': total_courses,
        'total_enrollments': total_enrollments,
        'grade_counts': json.dumps(list(grade_counts.values())),
        'avg_marks': round(avg_marks, 1) if avg_marks else 0,
        'top_students': top_students,
        'recent_students': recent_students,
    }
    return render(request, 'dashboard.html', context)


# ─── Student Views ────────────────────────────────────────────────────────────

class StudentListView(ListView):
    model = Student
    template_name = 'students/list.html'
    context_object_name = 'students'
    paginate_by = 10

    def get_queryset(self):
        qs = super().get_queryset()
        q = self.request.GET.get('q', '')
        if q:
            qs = qs.filter(name__icontains=q) | qs.filter(roll_no__icontains=q)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['query'] = self.request.GET.get('q', '')
        ctx['total'] = self.get_queryset().count()
        return ctx


class StudentDetailView(DetailView):
    model = Student
    template_name = 'students/detail.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        enrollments = Enrollment.objects.filter(
            student=self.object
        ).select_related('course', 'course__teacher').prefetch_related('grade')
        ctx['enrollments'] = enrollments
        return ctx


class StudentCreateView(CreateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/form.html'
    success_url = reverse_lazy('school:student-list')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['title'] = 'Add New Student'
        ctx['action'] = 'Add Student'
        return ctx

    def form_valid(self, form):
        with transaction.atomic():
            messages.success(self.request, f'Student "{form.instance.name}" added successfully!')
            return super().form_valid(form)


class StudentUpdateView(UpdateView):
    model = Student
    form_class = StudentForm
    template_name = 'students/form.html'
    success_url = reverse_lazy('school:student-list')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['title'] = f'Edit — {self.object.name}'
        ctx['action'] = 'Save Changes'
        return ctx

    def form_valid(self, form):
        with transaction.atomic():
            messages.success(self.request, f'Student "{form.instance.name}" updated!')
            return super().form_valid(form)


class StudentDeleteView(DeleteView):
    model = Student
    template_name = 'students/confirm_delete.html'
    success_url = reverse_lazy('school:student-list')

    def form_valid(self, form):
        with transaction.atomic():
            messages.success(self.request, 'Student deleted.')
            return super().form_valid(form)


# ─── Teacher Views ────────────────────────────────────────────────────────────

class TeacherListView(ListView):
    model = Teacher
    template_name = 'teachers/list.html'
    context_object_name = 'teachers'

    def get_queryset(self):
        qs = super().get_queryset().annotate(course_count=Count('courses'))
        q = self.request.GET.get('q', '')
        if q:
            qs = qs.filter(name__icontains=q)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['query'] = self.request.GET.get('q', '')
        return ctx


class TeacherCreateView(CreateView):
    model = Teacher
    form_class = TeacherForm
    template_name = 'teachers/form.html'
    success_url = reverse_lazy('school:teacher-list')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['title'] = 'Add New Teacher'
        ctx['action'] = 'Add Teacher'
        return ctx

    def form_valid(self, form):
        with transaction.atomic():
            messages.success(self.request, f'Teacher "{form.instance.name}" added!')
            return super().form_valid(form)


class TeacherUpdateView(UpdateView):
    model = Teacher
    form_class = TeacherForm
    template_name = 'teachers/form.html'
    success_url = reverse_lazy('school:teacher-list')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['title'] = f'Edit — {self.object.name}'
        ctx['action'] = 'Save Changes'
        return ctx

    def form_valid(self, form):
        with transaction.atomic():
            messages.success(self.request, f'Teacher "{form.instance.name}" updated!')
            return super().form_valid(form)


class TeacherDeleteView(DeleteView):
    model = Teacher
    template_name = 'teachers/confirm_delete.html'
    success_url = reverse_lazy('school:teacher-list')

    def form_valid(self, form):
        with transaction.atomic():
            messages.success(self.request, 'Teacher deleted.')
            return super().form_valid(form)


# ─── Course Views ─────────────────────────────────────────────────────────────

class CourseListView(ListView):
    model = Course
    template_name = 'courses/list.html'
    context_object_name = 'courses'

    def get_queryset(self):
        return super().get_queryset().select_related('teacher').annotate(
            student_count=Count('enrollments')
        )


class CourseDetailView(DetailView):
    model = Course
    template_name = 'courses/detail.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        enrollments = Enrollment.objects.filter(
            course=self.object, is_active=True
        ).select_related('student').prefetch_related('grade')
        ctx['enrollments'] = enrollments
        avg = Grade.objects.filter(
            enrollment__course=self.object
        ).aggregate(avg=Avg('marks'))['avg']
        ctx['avg_marks'] = round(avg, 1) if avg else 0
        return ctx


class CourseCreateView(CreateView):
    model = Course
    form_class = CourseForm
    template_name = 'courses/form.html'
    success_url = reverse_lazy('school:course-list')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['title'] = 'Add New Course'
        ctx['action'] = 'Add Course'
        return ctx

    def form_valid(self, form):
        with transaction.atomic():
            messages.success(self.request, f'Course "{form.instance.title}" created!')
            return super().form_valid(form)


class CourseUpdateView(UpdateView):
    model = Course
    form_class = CourseForm
    template_name = 'courses/form.html'
    success_url = reverse_lazy('school:course-list')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['title'] = f'Edit — {self.object.title}'
        ctx['action'] = 'Save Changes'
        return ctx

    def form_valid(self, form):
        with transaction.atomic():
            messages.success(self.request, f'Course "{form.instance.title}" updated!')
            return super().form_valid(form)


class CourseDeleteView(DeleteView):
    model = Course
    template_name = 'courses/confirm_delete.html'
    success_url = reverse_lazy('school:course-list')

    def form_valid(self, form):
        with transaction.atomic():
            messages.success(self.request, 'Course deleted.')
            return super().form_valid(form)


# ─── Enrollment Views ─────────────────────────────────────────────────────────

class EnrollmentListView(ListView):
    model = Enrollment
    template_name = 'enrollments/list.html'
    context_object_name = 'enrollments'

    def get_queryset(self):
        return super().get_queryset().select_related('student', 'course')


class EnrollmentCreateView(CreateView):
    model = Enrollment
    form_class = EnrollmentForm
    template_name = 'enrollments/form.html'
    success_url = reverse_lazy('school:enrollment-list')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['title'] = 'Enroll Student'
        ctx['action'] = 'Enroll'
        return ctx

    def form_valid(self, form):
        with transaction.atomic():
            messages.success(self.request, 'Student enrolled successfully!')
            return super().form_valid(form)


# ─── Grade Views ──────────────────────────────────────────────────────────────

class GradeCreateView(CreateView):
    model = Grade
    form_class = GradeForm
    template_name = 'grades/form.html'
    success_url = reverse_lazy('school:grade-report')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['title'] = 'Add Grade'
        ctx['action'] = 'Save Grade'
        return ctx

    def form_valid(self, form):
        with transaction.atomic():
            messages.success(self.request, 'Grade saved!')
            return super().form_valid(form)


def grade_report(request):
    grades = Grade.objects.select_related(
        'enrollment__student',
        'enrollment__course'
    ).order_by('-marks')

    # Filter by course
    course_id = request.GET.get('course')
    courses = Course.objects.all()
    if course_id:
        grades = grades.filter(enrollment__course__id=course_id)

    # Grade distribution
    grade_counts = {}
    for letter in ['A', 'B', 'C', 'D', 'F']:
        grade_counts[letter] = Grade.objects.filter(grade=letter).count()

    stats = Grade.objects.aggregate(
        avg=Avg('marks'),
        highest=Max('marks'),
        lowest=Min('marks'),
    )

    context = {
        'grades': grades,
        'courses': courses,
        'selected_course': course_id,
        'grade_counts_json': json.dumps(list(grade_counts.values())),
        'grade_counts': grade_counts,
        'stats': {k: round(v, 1) if v else 0 for k, v in stats.items()},
    }
    return render(request, 'grades/report.html', context)
