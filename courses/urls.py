from django.urls import path
from . import views

urlpatterns = [
    path('', views.CourseListView.as_view(), name='course_list'),
    path('create/', views.CourseCreateView.as_view(), name='course_create'),
    path('<slug:slug>/', views.CourseDetailView.as_view(), name='course_detail'),
    path('<slug:slug>/edit/', views.CourseUpdateView.as_view(), name='course_update'),
    path('<slug:course_slug>/module/add/', views.ModuleCreateView.as_view(), name='module_create'),
    path('<slug:course_slug>/module/<int:module_id>/lesson/add/', views.LessonCreateView.as_view(), name='lesson_create'),
]