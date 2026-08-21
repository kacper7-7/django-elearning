from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.contrib.auth.models import User
from django.views import generic
from django.views.generic import CreateView, UpdateView
from rest_framework.decorators import action
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.reverse import reverse_lazy
from rest_framework import viewsets
from .forms import CourseCreateForm, LessonCreateFrom

from .models import Course, Lesson, UserProgress
from .serializers import CourseSerializer, LessonSerializer, UserProgressSerializer, UserSerializer, \
    UserProgressCreateSerializer


class CourseListView(LoginRequiredMixin, generic.ListView):
    model = Course
    template_name = "courses/course-list.html"
    context_object_name = "courses"

class CourseDetailView(LoginRequiredMixin, generic.DetailView):
    model = Course
    template_name = "courses/course-detail.html"
    context_object_name = "course"

class CourseCreateView(LoginRequiredMixin, generic.CreateView):
    model = Course
    template_name = "courses/course-create.html"
    form_class = CourseCreateForm
    success_url = reverse_lazy("course:course-list")

class CourseUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = Course
    template_name = "courses/course-create.html"
    form_class = CourseCreateForm
    success_url = reverse_lazy("course:course-list")

class CourseDeleteView(LoginRequiredMixin, generic.DeleteView):
    model = Course
    template_name = "courses/course-confirm_delete.html"
    success_url = reverse_lazy("course:course-list")




class LessonListView(LoginRequiredMixin, generic.ListView):
    model = Lesson
    template_name = "courses/lesson-list.html"
    context_object_name = "lessons"


class LessonDetailView(LoginRequiredMixin, generic.DetailView):
    model = Lesson
    template_name = "courses/lesson-detail.html"
    context_object_name = "lesson"


class LessonCreateView(LoginRequiredMixin, generic.CreateView):
    model = Lesson
    template_name = "courses/lesson-create.html"
    form_class = LessonCreateFrom
    success_url = reverse_lazy("course:lesson-list")


class LessonUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = Lesson
    template_name = "courses/lesson-create.html"
    form_class = LessonCreateFrom
    success_url = reverse_lazy("course:lesson-list")


class LessonDeleteView(LoginRequiredMixin, generic.DeleteView):
    model = Lesson
    template_name = "courses/lesson-confirm-delete.html"
    success_url = reverse_lazy("course:lesson-list")



class CourseViewSet(viewsets.ModelViewSet):
    model = Course
    serializer_class = CourseSerializer
    queryset = Course.objects.prefetch_related("lessons")
    permission_classes = [IsAuthenticated]


class LessonViewSet(viewsets.ModelViewSet):
    model = Lesson
    serializer_class = LessonSerializer
    queryset = Lesson.objects.select_related("course")
    permission_classes = [IsAuthenticated]

    @action(detail=True, methods=["post"], url_name="complete-lesson", url_path="complete-lesson")
    def complete_lesson(self, request, pk=None):

        lesson = self.get_object()

        user_progress = UserProgress.objects.filter(lesson=lesson, user=request.user.pk).first()
        user_progress.is_completed = True
        user_progress.save()
        return Response({"status": "success", "message": f"Lesson {lesson.title} completed"})

class UserProgressViewSet(viewsets.ModelViewSet):
    model = UserProgress
    permission_classes = [IsAuthenticated]


    def get_queryset(self):
        return UserProgress.objects.select_related("user", "lesson").filter(user=self.request.user)

    def perform_create(self, serializer):
        return  serializer.save(user=self.request.user)

    def get_serializer_class(self):
        if self.action == "create":
            return UserProgressCreateSerializer
        return UserProgressSerializer

class UserViewSet(viewsets.ModelViewSet):
    model = User
    serializer_class = UserSerializer
    queryset = User.objects.all()