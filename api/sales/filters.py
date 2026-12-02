from django.db.models import Q

from django_filters import rest_framework as filters

from sales.models import Campaign, Enquiry, Lead, LeadFormField, LeadStage
from services.models import ServiceCategory, Service, FormField, Stage
from customers.models import Partner

from core.choices import DefaultStatusChoices, CampaignPlatformChoices

# --------------------------------------------------
# CAMPAIGN FILTER
# --------------------------------------------------
class CampaignFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    status = filters.ChoiceFilter(choices=DefaultStatusChoices.choices)
    platform = filters.ChoiceFilter(choices=CampaignPlatformChoices.choices)

    class Meta:
        model = Campaign
        fields = [
            'title', 'status', 'platform', 'start_date', 'end_date'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(title__icontains=value)
        )

# --------------------------------------------------
# ENQUIRY FILTER
# --------------------------------------------------
class EnquiryFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    status = filters.ChoiceFilter(choices=DefaultStatusChoices.choices)
    category = filters.ModelChoiceFilter(queryset=ServiceCategory.active_objects.all())
    service = filters.ModelChoiceFilter(queryset=Service.active_objects.all())

    class Meta:
        model = Enquiry
        fields = [
            'name', 'status', 'mobile', 'location', 'is_converted', 
            'action_date', 'is_lost', 'lost_reason', 'category', 'service'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) |
            Q(mobile__icontains=value) |
            Q(location__icontains=value) |
            Q(note__icontains=value)
        )

# --------------------------------------------------
# LEAD FILTER
# --------------------------------------------------
class LeadFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    status = filters.ChoiceFilter(choices=DefaultStatusChoices.choices)
    enquiry = filters.ModelChoiceFilter(queryset=Enquiry.active_objects.all())
    category = filters.ModelChoiceFilter(queryset=ServiceCategory.active_objects.all())
    service = filters.ModelChoiceFilter(queryset=Service.active_objects.all())
    partner = filters.ModelChoiceFilter(queryset=Partner.active_objects.all())

    class Meta:
        model = Lead
        fields = [
            'name', 'status', 'mobile', 'location', 'enquiry', 'is_converted',
            'action_date', 'is_lost', 'lost_reason', 'partner', 'category', 'service'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) |
            Q(mobile__icontains=value) |
            Q(location__icontains=value) |
            Q(note__icontains=value)
        )

# --------------------------------------------------
# LEAD FORM FIELD FILTER
# --------------------------------------------------
class LeadFormFieldFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    lead = filters.ModelChoiceFilter(queryset=Lead.active_objects.all())
    form_field = filters.ModelChoiceFilter(queryset=FormField.active_objects.all())

    class Meta:
        model = LeadFormField
        fields = [
            'lead', 'form_field', 'value'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(value__icontains=value) |
            Q(lead__name__icontains=value) |
            Q(lead__mobile__icontains=value) |
            Q(lead__location__icontains=value)
        )

# --------------------------------------------------
# STAGE FILTER
# --------------------------------------------------
class LeadStageFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    lead = filters.ModelChoiceFilter(queryset=Lead.active_objects.all())
    stage = filters.ModelChoiceFilter(queryset=Stage.active_objects.all())

    class Meta:
        model = LeadStage
        fields = [
            'lead', 'stage', 'is_completed', 'date_completed', 'description'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(lead__name__icontains=value) |
            Q(lead__mobile__icontains=value) |
            Q(lead__location__icontains=value)
        )