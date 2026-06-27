from django.shortcuts import render
from django.http import HttpResponse

def get_workers(request):
    return HttpResponse("Filial ishchilari")

def get_couriers(request):
    return HttpResponse("Yetkazib beruvchi kurierlar")
