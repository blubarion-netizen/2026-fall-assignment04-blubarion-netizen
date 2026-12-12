from rest_framework import serializers

from .models import Project, Task

# STUDENT TODO: Create project management serializers

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = ("id", "name", "description", "start_date", "end_date", "created_at", "updated_at")


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ("id", "project", "title", "description", "assigned_to", "status", "due_date", "created_at", "updated_at")
        
        

