from django.urls import path
from . import views

app_name = 'school'

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),

    # Students
    path('students/', views.StudentListView.as_view(), name='student-list'),
    path('students/<int:pk>/', views.StudentDetailView.as_view(), name='student-detail'),
    path('students/add/', views.StudentCreateView.as_view(), name='student-add'),
    path('students/<int:pk>/edit/', views.StudentUpdateView.as_view(), name='student-edit'),
    path('students/<int:pk>/delete/', views.StudentDeleteView.as_view(), name='student-delete'),

    # Teachers
    path('teachers/', views.TeacherListView.as_view(), name='teacher-list'),
    path('teachers/add/', views.TeacherCreateView.as_view(), name='teacher-add'),
    path('teachers/<int:pk>/edit/', views.TeacherUpdateView.as_view(), name='teacher-edit'),
    path('teachers/<int:pk>/delete/', views.TeacherDeleteView.as_view(), name='teacher-delete'),

    # Courses
    path('courses/', views.CourseListView.as_view(), name='course-list'),
    path('courses/<int:pk>/', views.CourseDetailView.as_view(), name='course-detail'),
    path('courses/add/', views.CourseCreateView.as_view(), name='course-add'),
    path('courses/<int:pk>/edit/', views.CourseUpdateView.as_view(), name='course-edit'),
    path('courses/<int:pk>/delete/', views.CourseDeleteView.as_view(), name='course-delete'),

    # Enrollments
    path('enrollments/', views.EnrollmentListView.as_view(), name='enrollment-list'),
    path('enrollments/add/', views.EnrollmentCreateView.as_view(), name='enrollment-add'),

    # Grades
    path('grades/report/', views.grade_report, name='grade-report'),
    path('grades/add/', views.GradeCreateView.as_view(), name='grade-add'),
]
