from django.urls import path
from api.services import views

app_name = 'api_services'

urlpatterns = [
    path('categories/list/', views.ServiceCategoryListView.as_view(), name='service-category-list'),
    path('category/details/<slug:slug>/', views.ServiceCategoryDetailView.as_view(), name='service-category-details'),

    path('list/', views.ServiceListView.as_view(), name='service-list'),
    path('details/<slug:slug>/', views.ServiceDetailView.as_view(), name='service-details'),

    path('form-fields/list/', views.FormFieldListView.as_view(), name='form-field-list'),
    path('form-field/details/<slug:slug>/', views.FormFieldDetailView.as_view(), name='form-field-details'),

    path('stage/list/', views.StageListView.as_view(), name='stage-list'),
    path('stage/details/<slug:slug>/', views.StageDetailView.as_view(), name='stage-details'),
]