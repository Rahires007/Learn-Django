from django.urls import path,include
from .views import StudentViewset

from rest_framework import routers

router= routers.DefaultRouter()
router.register(r'Students',StudentViewset)

urlpatterns=[
    path('',include(router.urls))
]