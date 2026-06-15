from rest_framework import routers, serializers
from django.contrib.auth.models import User
from .models import Task


class UserSerializer(serializers.HyperlinkedModelSerializer):
    class Meta:
        model = User
        fields = ["url", "username", "email", "is_staff"]

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ["id", "title", "description", "complete", "create_at"]
        read_only_fields = ["id", "create_at"]