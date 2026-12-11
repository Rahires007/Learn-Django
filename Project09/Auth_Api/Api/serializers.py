from rest_framework import serializers 
from django.contrib.auth.models import User

class SignupSerializer(serializers.ModelSerializer):
    password=serializers.CharField(write_only=True)
    class Meta:
        model=User
        fields=['first_name','last_name','email','username','password']
    def create(self,validate_data):
        user=User.objects.create_user(**validate_data)
        return user