from django.urls import path
from . import views

urlpatterns = [
    path('', views.guide_list, name='guide_list'),
    path('book/<int:pk>/', views.book_guide, name='book_guide'),
]
