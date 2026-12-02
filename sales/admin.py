from django.contrib import admin
from sales.models import Campaign, Enquiry, Lead, LeadFormField, LeadStage

# --------------------------------------------------
# CAMPAIGN ADMIN
# --------------------------------------------------
@admin.register(Campaign)
class CampaignAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'platform', 'id', 'start_date', 'end_date')
    search_fields = ('title', 'status', 'platform', 'start_date', 'end_date')
    list_filter = ('status', 'platform', 'start_date', 'end_date')

# --------------------------------------------------
# ENQUIRY ADMIN
# --------------------------------------------------
@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'status', 'mobile', 'location', 'category', 'service', 'is_converted', 'is_lost')
    search_fields = ('name', 'status', 'mobile', 'location', 'category', 'service',)
    list_filter = ('status', 'category', 'service', 'is_converted', 'is_lost')

# --------------------------------------------------
# LEAD ADMIN
# --------------------------------------------------
@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ('name', 'status', 'mobile', 'mobile', 'location', 'partner', 'category', 'service', 'is_converted', 'is_lost')
    search_fields = ('name', 'status', 'mobile', 'location', 'partner', 'category', 'service',)
    list_filter = ('status', 'partner', 'category', 'service', 'is_converted', 'is_lost')

# --------------------------------------------------
# LEAD FORM FIELD ADMIN
# --------------------------------------------------
@admin.register(LeadFormField)
class LeadFormFieldAdmin(admin.ModelAdmin):
    list_display = ('lead', 'form_field', 'value')
    search_fields = ('lead', 'form_field', 'value')
    list_filter = ('lead', 'form_field')

# --------------------------------------------------
# LEAD STAGE ADMIN
# --------------------------------------------------
@admin.register(LeadStage)
class LeadStageAdmin(admin.ModelAdmin):
    list_display = ('lead', 'stage', 'is_completed', 'date_completed')
    search_fields = ('lead', 'stage', 'is_completed', 'date_completed')
    list_filter = ('lead', 'stage', 'is_completed', 'date_completed')