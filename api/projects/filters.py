from django.db.models import Q

from django_filters import rest_framework as filters

from sales.models import Lead
from customers.models import Customer, Partner
from services.models import ServiceCategory, Service, FormField, Stage
from projects.models import Project, ProjectFormField, ProjectStage, ProjectDOR, Followup, Appointment, Warranty, AMC, ServiceCall

from core.choices import DefaultStatusChoices, FollowupChoices, WarrantyTypeChoices

# --------------------------------------------------
# PROJECT FILTER
# --------------------------------------------------
class ProjectFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    status = filters.ChoiceFilter(choices=DefaultStatusChoices.choices)
    lead = filters.ModelChoiceFilter(queryset=Lead.active_objects.all())
    category = filters.ModelChoiceFilter(queryset=ServiceCategory.active_objects.all())
    service = filters.ModelChoiceFilter(queryset=Service.active_objects.all())
    cuatomer = filters.ModelChoiceFilter(queryset=Customer.active_objects.all())
    partner = filters.ModelChoiceFilter(queryset=Partner.active_objects.all())

    class Meta:
        model = Project
        fields = [
            'title', 'lead', 'category', 'service', 'cuatomer', 'partner', 'site_location'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(title__icontains=value) |
            Q(customer__name__icontains=value) |
            Q(customer__location__icontains=value) |
            Q(site_location__icontains=value)
        )

# --------------------------------------------------
# PROJECT FORM FIELD FILTER
# --------------------------------------------------
class ProjectFormFieldFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    project = filters.ModelChoiceFilter(queryset=Project.active_objects.all())
    form_field = filters.ModelChoiceFilter(queryset=FormField.active_objects.all())

    class Meta:
        model = ProjectFormField
        fields = [
            'project', 'form_field', 'value'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(value__icontains=value)
        )

# --------------------------------------------------
# PROJECT STAGE FILTER
# --------------------------------------------------
class ProjectStageFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    project = filters.ModelChoiceFilter(queryset=Project.active_objects.all())
    stage = filters.ModelChoiceFilter(queryset=Stage.active_objects.all())

    class Meta:
        model = ProjectStage
        fields = [
            'project', 'stage', 'is_completed', 'date_completed'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(stage__title__icontains=value)
        )

# --------------------------------------------------
# PROJECT DOR FILTER
# --------------------------------------------------
class ProjectDORFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    project = filters.ModelChoiceFilter(queryset=Project.active_objects.all())

    class Meta:
        model = ProjectDOR
        fields = [
            'project', 'date'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(report__icontains=value)
        )

# --------------------------------------------------
# FOLLOWUP FILTER
# --------------------------------------------------
class FollowupFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    status = filters.ChoiceFilter(choices=FollowupChoices.choices)
    lead = filters.ModelChoiceFilter(queryset=Lead.active_objects.all())
    project = filters.ModelChoiceFilter(queryset=Project.active_objects.all())

    class Meta:
        model = Followup
        fields = [
            'lead', 'project', 'followup_date', 'status'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(report__icontains=value)
        )

# --------------------------------------------------
# APPOINTMENT FILTER
# --------------------------------------------------
class AppointmentFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    status = filters.ChoiceFilter(choices=FollowupChoices.choices)
    lead = filters.ModelChoiceFilter(queryset=Lead.active_objects.all())
    project = filters.ModelChoiceFilter(queryset=Project.active_objects.all())

    class Meta:
        model = Appointment
        fields = [
            'lead', 'project', 'date', 'status'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(report__icontains=value)
        )

# --------------------------------------------------
# WARRANTY FILTER
# --------------------------------------------------
class WarrantyFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    type = filters.ChoiceFilter(choices=WarrantyTypeChoices.choices)
    project = filters.ModelChoiceFilter(queryset=Project.active_objects.all())

    class Meta:
        model = Warranty
        fields = [
            'lead', 'project', 'type'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(item_name__icontains=value) |
            Q(serial_number__icontains=value)
        )

# --------------------------------------------------
# AMC FILTER
# --------------------------------------------------
class AMCFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    project = filters.ModelChoiceFilter(queryset=Project.active_objects.all())

    class Meta:
        model = AMC
        fields = [
            'project', 'from_date', 'to_date', 'duration', 'intervel_months'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(duration__icontains=value) |
            Q(intervel_months__icontains=value)
        )

# --------------------------------------------------
# AMC VISIT FILTER
# --------------------------------------------------
class AMCVisitFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    project = filters.ModelChoiceFilter(queryset=Project.active_objects.all())
    amc = filters.ModelChoiceFilter(queryset=AMC.active_objects.all())

    class Meta:
        model = AMC
        fields = [
            'project', 'amc', 'visit_date', 'is_completed', 'completed_at'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(note__icontains=value)
        )

# --------------------------------------------------
# SERVICE CALL FILTER
# --------------------------------------------------
class ServiceCallFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    status = filters.ChoiceFilter(DefaultStatusChoices.choices)
    project = filters.ModelChoiceFilter(queryset=Project.active_objects.all())
    customer = filters.ModelChoiceFilter(queryset=Customer.active_objects.all())

    class Meta:
        model = ServiceCall
        fields = [
            'project', 'customer', 'status', 'complaint_date', 'is_rectified', 'rectified_date'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(complaint__icontains=value) |
            Q(actual_issue__icontains=value) |
            Q(note__icontains=value)
        )