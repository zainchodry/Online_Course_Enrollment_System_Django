from django.views.generic import ListView, DetailView, CreateView, UpdateView
from django.urls import reverse_lazy
from django.shortcuts import get_object_or_404
from .models import Course, Module, Lesson
from .forms import CourseForm, ModuleForm, LessonForm
from .mixins import InstructorRequiredMixin, CourseOwnerMixin

class CourseListView(ListView):
    model = Course
    template_name = 'courses/course_list.html'
    context_object_name = 'courses'

    def get_queryset(self):
        # Instructors see their drafts and published courses; students see only published
        if self.request.user.is_authenticated and self.request.user.role == 'INSTRUCTOR':
            return Course.objects.filter(is_published=True) | Course.objects.filter(instructor=self.request.user)
        return Course.objects.filter(is_published=True)

class CourseDetailView(DetailView):
    model = Course
    template_name = 'courses/course_detail.html'
    context_object_name = 'course'

class CourseCreateView(InstructorRequiredMixin, CreateView):
    model = Course
    form_class = CourseForm
    template_name = 'courses/course_form.html'

    def form_valid(self, form):
        form.instance.instructor = self.request.user
        return super().form_valid(form)

class CourseUpdateView(InstructorRequiredMixin, CourseOwnerMixin, UpdateView):
    model = Course
    form_class = CourseForm
    template_name = 'courses/course_form.html'

class ModuleCreateView(InstructorRequiredMixin, CreateView):
    model = Module
    form_class = ModuleForm
    template_name = 'courses/module_form.html'

    def form_valid(self, form):
        course = get_object_or_404(Course, slug=self.kwargs.get('course_slug'))
        form.instance.course = course
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('course_detail', kwargs={'slug': self.kwargs.get('course_slug')})

class LessonCreateView(InstructorRequiredMixin, CreateView):
    model = Lesson
    form_class = LessonForm
    template_name = 'courses/lesson_form.html'

    def form_valid(self, form):
        module = get_object_or_404(Module, id=self.kwargs.get('module_id'), course__slug=self.kwargs.get('course_slug'))
        form.instance.module = module
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['module'] = get_object_or_404(Module, id=self.kwargs.get('module_id'))
        return context

    def get_success_url(self):
        return reverse_lazy('course_detail', kwargs={'slug': self.kwargs.get('course_slug')})