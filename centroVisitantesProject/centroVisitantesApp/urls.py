from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('area/<slug:slug>/', views.area_detail, name='area_detail'),
    path('reservas/', views.reservas, name='reservas'),
    path('ubicacion/', views.ubicacion, name='ubicacion'),
]
