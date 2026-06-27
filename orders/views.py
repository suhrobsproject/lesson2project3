from django.shortcuts import render
from django.http import HttpResponse

def get_offline_orders(request):
    return HttpResponse("Shu yerda qilingan buyurtmalar")

def get_online_orders(request):
    return HttpResponse("Online ilova yoki qo'ng'iroq orqali qilingan buyurtmalar")

