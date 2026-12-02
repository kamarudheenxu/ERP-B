from django.urls import path
from api.dashboard import views

app_name = 'api_dashboard'

urlpatterns = [
    path('', views.Dashboard.as_view(), name='dashboard'),
]