from django.contrib import admin
from django.urls import path, include

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', include('core.urls')),
    path('admin/', admin.site.urls),
    
    path('api/', include([
        path('auth/', include('api.auth.urls', namespace='api_auth')),
        path('dashboard/', include('api.dashboard.urls', namespace='api_dashboard')),
        path('accounts/', include('api.accounts.urls', namespace='api_accounts')),
        path('workforce/', include('api.workforce.urls', namespace='api_workforce')),
        # path('inventory/', include('api.inventory.urls', namespace='api_inventory')),
        path('customers/', include('api.customers.urls', namespace='api_customers')),
        path('partners/', include('api.partners.urls', namespace='api_partners')),
        path('service/', include('api.services.urls', namespace='api_services')),
        path('sales/', include('api.sales.urls', namespace='api_sales')),
    ]))
    
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)