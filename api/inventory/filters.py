from django.db.models import Q

from django_filters import rest_framework as filters

from inventory.models import Material, Vendor, InventoryIN, InventoryOut
from projects.models import Project

from core.choices import DefaultStatusChoices, EmployeeSalaryChoices

# --------------------------------------------------
# VENDOR FILTER
# --------------------------------------------------
class VendorFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    status = filters.ChoiceFilter(choices=DefaultStatusChoices.choices)

    class Meta:
        model = Vendor
        fields = [
            'name', 'status', 'location'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) |
            Q(location__icontains=value)
        )

# --------------------------------------------------
# MATERIAL FILTER
# --------------------------------------------------
class MaterialFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    status = filters.ChoiceFilter(choices=DefaultStatusChoices.choices)

    class Meta:
        model = Material
        fields = [
            'name', 'status', 'description'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) |
            Q(description__icontains=value)
        )

# --------------------------------------------------
# INVENTORY IN FILTER
# --------------------------------------------------
class InventoryINFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    status = filters.ChoiceFilter(choices=DefaultStatusChoices.choices)
    material = filters.ModelChoiceFilter(queryset=Material.active_objects.all())
    vendor = filters.ModelChoiceFilter(queryset=Vendor.active_objects.all())

    class Meta:
        model = InventoryIN
        fields = [
            'name', 'status', 'material', 'vendor', 'date', 
            'quantity', 'description'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) |
            Q(description__icontains=value)
        )

# --------------------------------------------------
# INVENTORY OUT FILTER
# --------------------------------------------------
class InventoryOutFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    status = filters.ChoiceFilter(choices=DefaultStatusChoices.choices)
    material = filters.ModelChoiceFilter(queryset=Material.active_objects.all())
    project = filters.ModelChoiceFilter(queryset=Project.active_objects.all())

    class Meta:
        model = InventoryOut
        fields = [
            'name', 'status', 'material', 'project', 'date', 
            'quantity', 'description'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(name__icontains=value) |
            Q(description__icontains=value)
        )