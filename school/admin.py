from django.contrib import admin
from .models import Student, Teacher, Course, Enrollment, Grade


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['name', 'roll_no', 'email', 'phone', 'created_at']
    search_fields = ['name', 'roll_no', 'email']
    list_filter = ['created_at']
    ordering = ['name']
    readonly_fields = ['created_at']


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['name', 'subject', 'email', 'joining_date', 'course_count']
    search_fields = ['name', 'subject', 'email']
    list_filter = ['joining_date']

    def course_count(self, obj):
        return obj.courses.count()
    course_count.short_description = 'Courses'


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['code', 'title', 'teacher', 'student_count']
    search_fields = ['title', 'code']
    list_filter = ['teacher']

    def student_count(self, obj):
        return obj.students.count()
    student_count.short_description = 'Students'


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ['student', 'course', 'enrolled_at', 'is_active']
    list_filter = ['is_active', 'enrolled_at']
    search_fields = ['student__name', 'course__title']


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ['get_student', 'get_course', 'marks', 'grade']
    list_filter = ['grade']
    search_fields = ['enrollment__student__name', 'enrollment__course__title']

    def get_student(self, obj):
        return obj.enrollment.student.name
    get_student.short_description = 'Student'

    def get_course(self, obj):
        return obj.enrollment.course.title
    get_course.short_description = 'Course'
