from django.urls import path
from api.inventory import views

app_name = 'api_inventory'

urlpatterns = [
    path('vendors/list/', views.VendorListView.as_view(), name='vendor-list'),
    path('vendor/details/<slug:slug>/', views.BankAccountDetailView.as_view(), name='vendor-details'),

    path('materials/list/', views.MaterialListView.as_view(), name='materials-list'),
    path('material/details/<slug:slug>/', views.MaterialDetailView.as_view(), name='material-details'),

    path('inventory-in/list/', views.InventoryINListView.as_view(), name='inventory-in-list'),
    path('inventory-in/details/<slug:slug>/', views.InventoryINDetailView.as_view(), name='inventory-in-details'),

    path('inventory-out/list/', views.InventoryOutListView.as_view(), name='inventory-out-list'),
    path('inventory-out/details/<slug:slug>/', views.InventoryOutDetailView.as_view(), name='inventory-out-details'),
]