from django.urls import path
from .views import get_branches, get_branches_adress



urlpatterns = [
    path('filiallar', get_branches),
    path('manzillar', get_branches_adress)
]