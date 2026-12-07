from django.shortcuts import render
from rest_framework.generics import ListAPIView,CreateAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView
from task_management.serializers import TaskSerializer
from rest_framework import authentication,permissions
from task_management.models import Task
# Create your views here.
class TaskListCreateView(ListAPIView,CreateAPIView):

    serializer_class=TaskSerializer

    authentication_classes=[authentication.TokenAuthentication]

    permission_classes=[permissions.IsAuthenticated]

    queryset=Task.objects.all()

    def perform_create(self,serializer):

        serializer.save(created_by=self.request.user)

class TaskRetrieveUpadteDeleteView(RetrieveAPIView,UpdateAPIView,DestroyAPIView):

    serializer_class=TaskSerializer

    queryset=Task.objects.all()
            

