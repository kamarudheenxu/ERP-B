from django.db.models import Q

from django_filters import rest_framework as filters

from services.models import ServiceCategory, Service, FormField, Stage

from core.choices import ServiceStatusChoices, FormTypeChoices, FormFieldTypeChoices, StageTypeChoices

# --------------------------------------------------
# SERVICE CATEGORY FILTER
# --------------------------------------------------
class ServiceCategoryFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    status = filters.ChoiceFilter(choices=ServiceStatusChoices.choices)

    class Meta:
        model = ServiceCategory
        fields = [
            'title', 'status'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(title__icontains=value)
        )

# --------------------------------------------------
# SERVICE FILTER
# --------------------------------------------------
class ServiceFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    status = filters.ChoiceFilter(choices=ServiceStatusChoices.choices)
    category = filters.ModelChoiceFilter(queryset=ServiceCategory.active_objects.all())

    class Meta:
        model = Service
        fields = [
            'title', 'status', 'category'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(title__icontains=value)
        )

# --------------------------------------------------
# FORM FIELD FILTER
# --------------------------------------------------
class FormFieldFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    form_type = filters.ChoiceFilter(choices=FormTypeChoices.choices)
    field_type = filters.ChoiceFilter(choices=FormFieldTypeChoices.choices)
    service = filters.ModelChoiceFilter(queryset=Service.active_objects.all())

    class Meta:
        model = FormField
        fields = [
            'title', 'form_type', 'field_type', 'service'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(title__icontains=value)
        )

# --------------------------------------------------
# STAGE FILTER
# --------------------------------------------------
class StageFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    stage_type = filters.ChoiceFilter(choices=StageTypeChoices.choices)
    service = filters.ModelChoiceFilter(queryset=Service.active_objects.all())

    class Meta:
        model = Stage
        fields = [
            'title', 'stage_type', 'service'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(title__icontains=value)
        )