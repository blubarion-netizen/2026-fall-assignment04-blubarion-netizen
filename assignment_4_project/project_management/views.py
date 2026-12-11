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


# STUDENT TODO: use the modelviewset to create the endpoint


