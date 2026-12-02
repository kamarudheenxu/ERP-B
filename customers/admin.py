from django.contrib import admin
from customers.models import Customer, Partner

# --------------------------------------------------
# CUSTOMER ADMIN
# --------------------------------------------------
@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'status', 'mobile', 'email', 'location')
    search_fields = ('name', 'status', 'mobile', 'email', 'location')
    list_filter = ('status',)

# --------------------------------------------------
# PARTNER ADMIN
# --------------------------------------------------
@admin.register(Partner)
class PartnerAdmin(admin.ModelAdmin):
    list_display = ('name', 'status', 'mobile', 'email', 'location')
    search_fields = ('name', 'status', 'mobile', 'email', 'location')
    list_filter = ('status',)