from django.urls import path
from . import views

urlpatterns = [
    path('my-courses/', views.MyEnrollmentsListView.as_view(), name='my_enrollments'),
    path('enroll/<slug:slug>/', views.EnrollCourseView.as_view(), name='course_enroll'),
    path('learn/<slug:course_slug>/', views.CourseLearnView.as_view(), name='course_learn'),
    path('learn/<slug:course_slug>/lesson/<int:lesson_id>/toggle/', views.ToggleLessonProgressView.as_view(), name='toggle_progress'),
]