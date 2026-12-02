from django.urls import path
from core import views

urlpatterns = [
    path('', views.index, name='index'),
    path('api-endpoints/', views.api_endpoints, name='api-endpoints')
]