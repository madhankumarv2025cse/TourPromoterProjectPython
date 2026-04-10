from django.urls import path
from . import views

urlpatterns = [
    path('', views.itinerary_list, name='itinerary_list'),
    path('add/', views.itinerary_create, name='itinerary_create'),
]
