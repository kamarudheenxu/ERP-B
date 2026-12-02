from django.urls import path
from api.sales import views

app_name = 'api_sales'

urlpatterns = [
    path('campaigns/list/', views.CampaignListView.as_view(), name='campaigns-list'),
    path('campaign/details/<slug:slug>/', views.CampaignDetailView.as_view(), name='campaign-details'),

    path('enquiries/list/', views.EnquiryListView.as_view(), name='enquiries-list'),
    path('enquiry/details/<slug:slug>/', views.EnquiryDetailView.as_view(), name='enquiry-details'),

    path('leads/list/', views.LeadListView.as_view(), name='leads-list'),
    path('lead/details/<slug:slug>/', views.LeadDetailView.as_view(), name='lead-details'),
]