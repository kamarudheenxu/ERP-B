from django.contrib import admin
from inventory.models import Vendor, Material, InventoryIN, InventoryOut

# --------------------------------------------------
# VENDOR ADMIN
# --------------------------------------------------
@admin.register(Vendor)
class VendorAdmin(admin.ModelAdmin):
    list_display = ('name', 'status', 'mobile', 'email', 'location')
    search_fields = ('name', 'status', 'mobile', 'email', 'location')
    list_filter = ('status',)

# --------------------------------------------------
# MATERIAL ADMIN
# --------------------------------------------------
@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = ('name', 'unit', 'stock')
    search_fields = ('name', 'unit', 'stock')
    list_filter = ('unit',)

# --------------------------------------------------
# INVENTORY IN ADMIN
# --------------------------------------------------
@admin.register(InventoryIN)
class InventoryINAdmin(admin.ModelAdmin):
    list_display = ('material', 'vendor', 'date', 'quantity', 'unit_price', 'total_amount')
    search_fields = ('material', 'vendor', 'date', 'quantity', 'unit_price', 'total_amount')
    list_filter = ('material', 'vendor', 'date')

# --------------------------------------------------
# INVENTORY OUT ADMIN
# --------------------------------------------------
@admin.register(InventoryOut)
class InventoryOutAdmin(admin.ModelAdmin):
    list_display = ('material', 'project', 'date', 'quantity')
    search_fields = ('material', 'project', 'date', 'quantity')
    list_filter = ('material', 'project', 'date')