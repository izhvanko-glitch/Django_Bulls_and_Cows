from django.urls import path
from . import views

urlpatterns = [
    path('', views.play_game, name='play_game'),
    path('new/', views.new_game, name='new_game'),
]