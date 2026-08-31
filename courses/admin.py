from django.contrib import admin
from .models import Category, Course, Module, Lesson

class ModuleInline(admin.StackedInline):
    model = Module
    extra = 1

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('title',)}

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'instructor', 'category', 'price', 'is_published']
    list_filter = ['is_published', 'category']
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ModuleInline]

admin.site.register(Lesson)