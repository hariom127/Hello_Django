from . import views
from django.urls import path

urlpatterns = [
    path('', views.all_suits, name='all_suits'),
    path('suit/<int:suit_id>/', views.suit_details, name='suit_details'),
    path('weapon/add/', views.add_weapon, name='add_weapon'),
]
