from django.contrib.auth.mixins import AccessMixin
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from .models import Enrollment
from courses.models import Course

class StudentRequiredMixin(AccessMixin):
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated or request.user.role != 'STUDENT':
            messages.error(request, "Only students can access this area.")
            return redirect('course_list')
        return super().dispatch(request, *args, **kwargs)

class EnrolledStudentMixin(AccessMixin):
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.error(request, "Please log in to access this content.")
            return redirect('login')

        course = get_object_or_404(Course, slug=self.kwargs.get('course_slug'))
        
        # Admins and the course instructor bypass enrollment checks
        if request.user.role == 'ADMIN' or course.instructor == request.user:
            return super().dispatch(request, *args, **kwargs)

        # Check if the student has an active, paid enrollment
        enrollment = Enrollment.objects.filter(student=request.user, course=course, is_active=True).first()
        if not enrollment or (enrollment.payment.status != 'SUCCESSFUL' and course.price > 0):
            messages.warning(request, "You must be enrolled and have completed payment to view this course.")
            return redirect('course_detail', slug=course.slug)
            
        # Attach the enrollment to the view for easy access later
        self.enrollment = enrollment
        return super().dispatch(request, *args, **kwargs)