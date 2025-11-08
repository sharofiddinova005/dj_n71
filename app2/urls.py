from django.contrib import admin
from django.urls import path,include
from app2.views import *
urlpatterns = [

    path('admin/', admin.site.urls),
    path('n1/', n1),
    path('n2/', n2),
    path('n3/', n3),
]