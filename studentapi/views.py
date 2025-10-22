from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import StudentRegistration              
from .serializers import StudentSerializer            


@api_view(['POST'])
def register_student(request):
    serializer = StudentSerializer(data=request.data)  
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)  




@api_view(['GET'])
def list_students(request):
    students = StudentRegistration.objects.all()      
    serializer = StudentSerializer(students, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)