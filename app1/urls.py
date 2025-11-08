from django.urls import path
from app1.views import *
urlpatterns = [

    path('salom1/', salom1),
    path('dunyo1/', dunyo1),
    path('student/', student),
]