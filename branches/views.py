from django.shortcuts import render
from django.http import HttpResponse

def get_branches(request):
    return HttpResponse("Barcha filiallar ro'yhati")

def get_branches_adress(request):
    return HttpResponse("Filiallar adreslari va telefon raqamlari")

