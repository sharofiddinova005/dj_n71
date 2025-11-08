from django.shortcuts import render
from django.http import HttpResponse


def salom1(request):
    return HttpResponse("salom 1")

def dunyo1(request):
    return HttpResponse("salom, dunyo 1")

def student(request):
    return HttpResponse("oquvchilar")