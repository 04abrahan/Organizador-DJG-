from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_tareas, name='lista_tareas'),
    path('api/tareas/', views.api_tareas, name='api_tareas'),
]