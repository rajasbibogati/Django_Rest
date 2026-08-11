from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Student
from .serializers import StudentSerializer


#class based views so that when we use http methods, it can correspond to the methods accordingly

class StudentAPIView(APIView):
    def get(self, request):
        students= Student.objects.all() #fetching all the students from the database
        serializer= StudentSerializer(students, many=True) #json format ma serialize garni pythonobjects lai
        return Response(serializer.data)
