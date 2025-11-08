from django.shortcuts import render
from django.http import HttpResponse
from django.http import *
# Create your views here.


def salom(request):
    return HttpResponse("salom dunyo")

def dunyo(request):
    return HttpResponse("dars1 uchun mahsus")


