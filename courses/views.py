from django.shortcuts import render
from django.views import generic
from django.views.generic import CreateView, UpdateView
from rest_framework.reverse import reverse_lazy
from .forms import CourseCreateForm, LessonCreateFrom

from .models import Course, Lesson, UserProgress


class CourseListView(generic.ListView):
    model = Course
    template_name = "courses/course-list.html"
    context_object_name = "courses"

class CourseDetailView(generic.DetailView):
    model = Course
    template_name = "courses/course-detail.html"
    context_object_name = "course"

class CourseCreateView(generic.CreateView):
    model = Course
    template_name = "courses/course-create.html"
    form_class = CourseCreateFrom
    success_url = reverse_lazy("course:course-list")

class CourseUpdateView(generic.UpdateView):
    model = Course
    template_name = "courses/course-create.html"
    form_class = CourseCreateFrom
    success_url = reverse_lazy("course:course-list")

class CourseDeleteView(generic.DeleteView):
    model = Course
    template_name = "courses/course-confirm_delete.html"
    success_url = reverse_lazy("course:course-list")




class LessonListView(generic.ListView):
    model = Course
    template_name = "courses/lesson-list.html"
    context_object_name = "lessons"


class LessonDetailView(generic.DetailView):
    model = Course
    template_name = "courses/lesson-detail.html"
    context_object_name = "course"

class LessonCreateView(generic.CreateView):
    model = Course
    template_name = "courses/lesson-create.html"
    form_class = LessonCreateFrom
    success_url = reverse_lazy("course:lesson-list")

class LessonUpdateView(generic.UpdateView):
    model = Course
    template_name = "courses/lesson-create.html"
    form_class = LessonCreateFrom
    success_url = reverse_lazy("course:lesson-list")

class LessonDeleteView(generic.DeleteView):
    model = Course
    template_name = "courses/lesson-confirm_delete.html"
    success_url = reverse_lazy("course:lesson-list")


