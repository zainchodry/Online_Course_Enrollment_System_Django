from django.contrib.auth.mixins import AccessMixin, UserPassesTestMixin
from django.shortcuts import get_object_or_404
from .models import Course

class InstructorRequiredMixin(AccessMixin):
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated or request.user.role not in ['INSTRUCTOR', 'ADMIN']:
            return self.handle_no_permission()
        return super().dispatch(request, *args, **kwargs)

class CourseOwnerMixin(UserPassesTestMixin):
    def test_func(self):
        course = get_object_or_404(Course, slug=self.kwargs.get('slug'))
        return self.request.user == course.instructor or self.request.user.role == 'ADMIN'