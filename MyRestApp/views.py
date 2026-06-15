from django.shortcuts import render
from django.contrib.auth.models import User
from rest_framework import viewsets
from django.db import models
from rest_framework.decorators import action
from .serializers import UserSerializer, TaskSerializer
from .models import Task
from .paginations import TaskPagination
from rest_framework.response import Response
# Create your views here.

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    pagination_class = TaskPagination

    def get_queryset(self):
        queryset = Task.objects.all()

        complete_params = self.request.query_params.get('complete', None)

        if complete_params is not None:
            if complete_params.lower() == 'true':
                complete_params = True
            elif complete_params.lower() == 'false':
                complete_params = False

            queryset = queryset.filter(complete=complete_params)


        search_params = self.request.query_params.get('Search', None)
        if search_params:
           queryset = queryset.filter(
                models.Q(title__icontains=search_params) |
                models.Q(description__icontains=search_params)
            )

        ordering_params = self.request.query_params.get('ordering', None)
        if ordering_params:
            queryset.order_by(ordering_params)

        return queryset


    @action(detail=False, methods=['get'])
    def stats(self, request):
       total = Task.objects.count()
       completed = Task.objects.filter(complete=True).count()
       not_completed = Task.objects.filter(complete=False).count()

       return Response({
           "total": total,
            "complete": completed,
           "not_completed": not_completed
       })

