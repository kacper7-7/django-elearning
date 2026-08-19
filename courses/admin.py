from django.contrib import admin
from django.contrib.admin import ModelAdmin

from .models import Course, Lesson, UserProgress

@admin.register(Course)
class CourseAdmin(ModelAdmin):
    pass


@admin.register(Lesson)
class LessonAdmin(ModelAdmin):
    pass


@admin.register(UserProgress)
class UserProgressAdmin(ModelAdmin):
    pass

