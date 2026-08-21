from django.urls import path, include
from rest_framework.routers import DefaultRouter

from courses.views import CourseListView, LessonListView, CourseDeleteView, CourseDetailView, CourseCreateView, \
    CourseUpdateView, LessonDetailView, LessonUpdateView, LessonCreateView, LessonDeleteView, CourseViewSet, \
    LessonViewSet, UserProgressViewSet, UserViewSet

app_name = "course"

router = DefaultRouter()
router.register("courses", CourseViewSet, basename="course")
router.register("lessons", LessonViewSet, basename="lesson")
router.register("user-progress", UserProgressViewSet, basename="user-progress")
router.register("users", UserViewSet, basename="user")

urlpatterns = [
    path("", CourseListView.as_view(), name="course-list"),
    path("courses/<int:pk>/", CourseDetailView.as_view(), name="course-detail"),
    path("courses/create/", CourseCreateView.as_view(), name="course-create"),
    path("courses/<int:pk>/update/", CourseUpdateView.as_view(), name="course-update"),
    path("courses/<int:pk>/delete/", CourseDeleteView.as_view(), name="course-delete"),

    path("lessons/", LessonListView.as_view(), name="lesson-list"),
    path("lessons/<int:pk>/", LessonDetailView.as_view(), name="lesson-detail"),
    path("lessons/create/", LessonCreateView.as_view(), name="lesson-create"),
    path("lessons/<int:pk>/update/", LessonUpdateView.as_view(), name="lesson-update"),
    path("lessons/<int:pk>/delete/", LessonDeleteView.as_view(), name="lesson-delete"),
    path("api/", include(router.urls))
]