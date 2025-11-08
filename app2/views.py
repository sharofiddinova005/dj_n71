from django.shortcuts import render
from django.http import HttpResponse

def n1(request):
    return HttpResponse("hayot gozal")

def n2(request):
    return HttpResponse("hayot 2")

def n3(request):
    return HttpResponse("hayot 3")



