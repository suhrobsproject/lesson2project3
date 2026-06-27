from django.urls import path
from .views import get_offline_orders, get_online_orders


urlpatters = [
    path('orders', get_offline_orders),
    path('online-orders', get_online_orders)
]