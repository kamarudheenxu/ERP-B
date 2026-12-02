from django.contrib import admin
from services.models import ServiceCategory, Service, FormField, Stage

# --------------------------------------------------
# SERVICE CATEGORY ADMIN
# --------------------------------------------------
@admin.register(ServiceCategory)
class ServiceCategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'description', 'id', 'date_added', 'date_updated')
    search_fields = ('title', 'status', 'date_added', 'date_updated')
    list_filter = ('status', 'date_added', 'date_updated')

# --------------------------------------------------
# SERVICE ADMIN
# --------------------------------------------------
@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'category', 'id', 'date_added', 'date_updated')
    search_fields = ('title', 'status', 'category', 'date_added', 'date_updated')
    list_filter = ('status', 'category', 'date_added', 'date_updated')

# --------------------------------------------------
# FORM FIELD ADMIN
# --------------------------------------------------
@admin.register(FormField)
class FormFieldAdmin(admin.ModelAdmin):
    list_display = ('title', 'service', 'field_type', 'form_type', 'sort_order', 'id', 'date_added', 'date_updated')
    search_fields = ('title', 'service', 'field_type', 'form_type', 'sort_order', 'date_added', 'date_updated')
    list_filter = ('service', 'field_type', 'form_type', 'sort_order', 'date_added', 'date_updated')

# --------------------------------------------------
# STAGE ADMIN
# --------------------------------------------------
@admin.register(Stage)
class StageAdmin(admin.ModelAdmin):
    list_display = ('title', 'service', 'stage_type', 'sort_order', 'id', 'date_added', 'date_updated')
    search_fields = ('title', 'service', 'stage_type', 'sort_order', 'date_added', 'date_updated')
    list_filter = ('service', 'stage_type', 'sort_order', 'date_added', 'date_updated')