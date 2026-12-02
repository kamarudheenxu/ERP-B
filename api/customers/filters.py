from django.db.models import Q

from django_filters import rest_framework as filters

from customers.models import Customer

from core.choices import DefaultStatusChoices

# --------------------------------------------------
# CUSTOMER FILTER
# --------------------------------------------------
class CustomerFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    status = filters.ChoiceFilter(choices=DefaultStatusChoices.choices)

    class Meta:
        model = Customer
        fields = [
            'name', 'status', 'mobile', 'location'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) |
            Q(mobile__icontains=value) |
            Q(location__icontains=value)
        )