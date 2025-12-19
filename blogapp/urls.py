from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('crear/', views.crear_post, name='crear_post'),
    path('eliminar/<slug:slug>/', views.eliminar_post, name='eliminar_post'),
    path('comentar/<slug:slug>/', views.comentar, name='comentar'),
    path('denunciar/<slug:slug>/', views.denunciar, name='denunciar'),
    path('registro/', views.registro, name='registro'),
]
