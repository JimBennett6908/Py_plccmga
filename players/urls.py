from django.urls import path
from . import views

urlpatterns = [
    path('players/', views.players, name='players'),
    path('players/history/<int:id>', views.history, name='history'),
    path('players/detail/<int:id>', views.detail, name='detail'),
]