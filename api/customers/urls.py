from django.urls import path
from api.customers import views

app_name = 'api_customers'

urlpatterns = [
    path('list/', views.CustomerListView.as_view(), name='customer-list'),
    path('details/<slug:slug>/', views.CustomerDetailView.as_view(), name='customer-details'),
]