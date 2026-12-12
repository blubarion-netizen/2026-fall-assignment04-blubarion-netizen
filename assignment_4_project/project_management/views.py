from django.shortcuts import render

from rest_framework.views import APIView

from rest_framework.response import Response
from rest_framework import status, viewsets

from rest_framework.permissions import IsAuthenticated

# STUDENT TODO: import models, serializers and permissions
from .models import Project, Task
from .serializers import ProjectSerializer, TaskSerializer
from .permissions import IsProjectManager

# STUDENT TODO: use APIView to create the endpoints for the Project model.

class ProjectAPIView(APIView):

    def get_permissions(self):
        if self.request.method == "POST":
            return [IsProjectManager()]
        return [IsAuthenticated()]

    def get(self, request, pk=None):
        if pk:
            try:
                project = Project.objects.get(pk=pk)
            except Project.DoesNotExist:
                return Response({"error": "Project not found."}, status=status.HTTP_404_NOT_FOUND)
            serializer = ProjectSerializer(project)
            return Response(serializer.data, status=status.HTTP_200_OK)

        projects = Project.objects.all()
        serializer = ProjectSerializer(projects, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = ProjectSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    


# STUDENT TODO: use the modelviewset to create the endpoint


