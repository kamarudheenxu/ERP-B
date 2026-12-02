from django.urls import path
from api.partners import views

app_name = 'api_partners'

urlpatterns = [
    path('list/', views.PartnerListView.as_view(), name='partner-list'),
    path('details/<slug:slug>/', views.PartnerDetailView.as_view(), name='partner-details'),
]