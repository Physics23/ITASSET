from django.contrib import admin
from django.urls import path, include

from . import views

urlpatterns = [
    
    path('', views.asset_list, name = 'asset_list'),
    path('add/', views.add_asset, name = 'add_asset'),
    path('update/<int:pk>/', views.update_asset, name = 'update_asset'),
    
]

