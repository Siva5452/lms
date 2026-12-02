from django.shortcuts import render

# Create your views here.
from rest_framework.generics import ListAPIView,CreateAPIView,RetrieveAPIView,UpdateAPIView,DestroyAPIView
from review_management.serializers import ReviewSerializer
from rest_framework import authentication,permissions
from review_management.models import Review
from accounts.models import StudentProfile

class ReviewListCreateView(ListAPIView,CreateAPIView):

    authentication_classes=[authentication.TokenAuthentication]

    permission_classes=[permissions.IsAuthenticated]

    serializer_class=ReviewSerializer

    queryset=Review.objects.all()

    def perform_create(self,serializer):

        serializer.save()

class ReviewRetrieveUpdateDelete(RetrieveAPIView,UpdateAPIView,DestroyAPIView):

    authentication_classes=[authentication.TokenAuthentication]

    permission_classes=[permissions.IsAuthenticated]

    serializer_class=ReviewSerializer

    queryset=Review.objects.all()

    
        


