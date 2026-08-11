from django.shortcuts import render
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Teacher
from .serializer import TeacherSerializer


#class based views so that when we use http methods, it can correspond to the methods accordingly

class TeacherAPIView(APIView):
    def get(self, request):
        teachers= Teacher.objects.all() #fetching all the teachers from the database
        serializer= TeacherSerializer(teachers, many=True) #json format ma serialize garni pythonobjects lai
        return Response(serializer.data)
