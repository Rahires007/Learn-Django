from django.shortcuts import render
from django.contrib.auth import authenticate,login,logout
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import SignupSerializer
from django.contrib.auth.models import User
# Create your views here.
@api_view(["POST"])
def SignupView(request):
    if request.method=="POST":
        serializer=SignupSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    else:
        return Response({"Error":"Error in Request"},status=status.HTTP_400_BAD_REQUEST)

@api_view(["POST"])
def LoginView(request):
    if request.method=="POST":
        username=request.data.get("username")
        password=request.data.get("password")
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            serializer=SignupSerializer(user)
            return Response(serializer.data,status=status.HTTP_200_OK)
        else:
            return Response({"Message":"User Not Found !..."},status=status.HTTP_400_BAD_REQUEST)
    else:
        return Response({"Error":"Something Error inside Reqeust"},status=status.HTTP_400_BAD_REQUEST)
    
@api_view(["POST"])
def LogoutView(request):
    logout(request)
    return Response({"Message":"Log Out Successfully !..."},status=status.HTTP_200_OK)