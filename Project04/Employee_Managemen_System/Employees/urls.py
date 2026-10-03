from django.urls import path 
from .views import *
urlpatterns=[
    path('',Login,name="Login"),
    path('Dashboard/',Dashboard,name="Dashboard"),
    path('Form/',Form,name="Form"),
    path('Delete/<int:pk>/',Delete,name="Delete"),
    path('Edit/<int:pk>/',Edit,name="Edit"),
    path('Logout/',Logout,name="Logout")
]