from django.forms.models import ModelForm
from courses.models import Lesson, Course


class CourseCreateForm(ModelForm):
    class Meta:
        model = Course
        fields = ["title", "description"]


class LessonCreateFrom(ModelForm):
    class Meta:
        model = Lesson
        fields = ["course", "title", "video_url", "order"]