from django.contrib import admin
from django.urls import path,include
from app3.views import *
urlpatterns = [

    path('admin/', admin.site.urls),
    path('mmm/', mmm),
    path('mmm2/', mmm2),
    path('mmm3/', mmm3),

]