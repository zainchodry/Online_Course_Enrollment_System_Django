from django.views.generic import ListView, DetailView, View
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from django.utils import timezone
from .models import Enrollment, Payment, LessonProgress
from courses.models import Course, Lesson
from .mixins import StudentRequiredMixin, EnrolledStudentMixin
import uuid

class MyEnrollmentsListView(StudentRequiredMixin, ListView):
    model = Enrollment
    template_name = 'enrollments/my_courses.html'
    context_object_name = 'enrollments'

    def get_queryset(self):
        return Enrollment.objects.filter(student=self.request.user, is_active=True)

class EnrollCourseView(StudentRequiredMixin, View):
    def post(self, request, slug):
        course = get_object_or_404(Course, slug=slug)
        
        enrollment, created = Enrollment.objects.get_or_create(
            student=request.user, 
            course=course
        )

        if created:
            # Simulate Checkout Logic
            if course.price == 0:
                Payment.objects.create(
                    enrollment=enrollment, 
                    amount=0, 
                    status='SUCCESSFUL', 
                    transaction_id=f"FREE_{uuid.uuid4().hex[:8]}"
                )
                messages.success(request, f"Successfully enrolled in {course.title}!")
            else:
                Payment.objects.create(
                    enrollment=enrollment, 
                    amount=course.price, 
                    status='PENDING' # In production, redirect to Stripe/PayPal here
                )
                messages.info(request, "Enrollment created. Please complete your payment.")
                # Redirect to a mock payment page or dashboard
                return redirect('my_enrollments')
        else:
            messages.info(request, "You are already enrolled in this course.")
            
        return redirect('course_learn', course_slug=course.slug)

class CourseLearnView(EnrolledStudentMixin, DetailView):
    model = Course
    template_name = 'enrollments/course_learn.html'
    context_object_name = 'course'
    slug_url_kwarg = 'course_slug'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Fetch progress for the current student
        if hasattr(self, 'enrollment'):
            completed_lesson_ids = self.enrollment.progress.filter(
                is_completed=True
            ).values_list('lesson_id', flat=True)
            context['completed_lesson_ids'] = list(completed_lesson_ids)
        return context

class ToggleLessonProgressView(EnrolledStudentMixin, View):
    def post(self, request, course_slug, lesson_id):
        lesson = get_object_or_404(Lesson, id=lesson_id, module__course__slug=course_slug)
        
        progress, created = LessonProgress.objects.get_or_create(
            enrollment=self.enrollment,
            lesson=lesson
        )
        
        progress.is_completed = not progress.is_completed
        progress.save()
        
        status = "completed" if progress.is_completed else "incomplete"
        messages.success(request, f"Lesson marked as {status}.")
        return redirect('course_learn', course_slug=course_slug)