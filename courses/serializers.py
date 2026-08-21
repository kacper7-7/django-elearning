from rest_framework import serializers
from courses.models import Course, Lesson, UserProgress
from django.contrib.auth.models import User

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ["id", "title", "description"]



class LessonSerializer(serializers.ModelSerializer):
    video_url = serializers.URLField(default="https://www.examplevideoexamplevideoexamplevideoexamplevideoexamplevideo.comexamplevideo")

    class Meta:
        model = Lesson
        fields = ["id", "course", "title", "video_url", "order"]


class UserProgressSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProgress
        fields = ["id", "user", "lesson", "is_completed"]

class UserProgressCreateSerializer(serializers.ModelSerializer):
    is_completed = serializers.BooleanField(default=False)

    class Meta:
        model = UserProgress
        fields = ["id", "lesson", "is_completed"]


class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, style={"input_type": "password"})

    class Meta:
        model = User
        fields = ["id", "username", "password"]


    def create(self, validated_data):
        password = validated_data.pop("password")
        user = User.objects.create_user(**validated_data)

        if password:
            user.set_password(password)
            user.save()

        return user