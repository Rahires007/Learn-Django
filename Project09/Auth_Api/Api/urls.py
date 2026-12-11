from django.urls import path
from .views import *

urlpatterns=[
    path('Signup/',SignupView),
    path('Login/',LoginView),
    path('Logout/',LogoutView)
]