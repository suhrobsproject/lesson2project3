from django.urls import path
from .views import get_couriers, get_workers


urlpatterns = [
    path('ishchilar', get_workers),
    path('kuriyerlar', get_couriers)
]