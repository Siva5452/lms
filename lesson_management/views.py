from django.shortcuts import render
from rest_framework.generics import CreateAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView
from rest_framework import authentication,permissions
from lesson_management.serializers import LessonSerializer
# Create your views here.
class LessonCreateView(CreateAPIView):

    authentication=[authentication.TokenAuthentication]

    permission_classes=[permissions.IsAuthenticated]

    serializer_class=LessonSerializer

    def perform_create(self,serializer):

        module_id=self.kwargs.get("pk")

        module_object=