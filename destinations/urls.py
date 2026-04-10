from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('destinations/', views.destination_list, name='destination_list'),
    path('destinations/add/', views.DestinationCreateView.as_view(), name='destination_add'),
    path('destinations/<int:pk>/', views.destination_detail, name='destination_detail'),
]
