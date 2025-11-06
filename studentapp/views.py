from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from.models import Student
from .serializer import StudentSerializer
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from .serializer import LoginSerializer
from rest_framework.permissions import IsAuthenticated
class StudentApi(APIView):
    permission_classes=[IsAuthenticated]
    def get(self,request):
        queryset=Student.objects.all()
        serializer= StudentSerializer(queryset,many=True)
        return Response({
            "status":True,
             "data" :serializer.data
        }) 
class LoginAPI(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)

        if serializer.is_valid():
            username = serializer.validated_data['username']
            password = serializer.validated_data['password']

            user = authenticate(username=username, password=password)
            if user:
                token, created = Token.objects.get_or_create(user=user)
                return Response({
                    "status": True,
                    "token": token.key,
                    "message": "Login Successful"
                })

            return Response({
                "status": False,
                "message": "Invalid credentials"
            })

        return Response({
            "status": False,
            "errors": serializer.errors
        })