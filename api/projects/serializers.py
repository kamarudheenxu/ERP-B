from rest_framework import serializers

from sales.models import Lead
from customers.models import Customer, Partner
from services.models import ServiceCategory, Service
from projects.models import Project, ProjectDOR, Followup, Appointment, Warranty, AMC, AMCVisit, ServiceCall

from api.partners.serializers import PartnerMinimalSerializer
from api.sales.serializers import LeadMinimalSerializer
from api.customers.serializers import CustomerMinimalSerializer
from api.services.serializers import ServiceCategoryMinimalSerializer, ServiceMinimalSerializer

from core.mixins import RepMixin

# --------------------------------------------------
# PROJECT SERIALIZER
# --------------------------------------------------
class ProjectSerializer(RepMixin, serializers.ModelSerializer):
    lead = LeadMinimalSerializer(read_only=True)
    lead_id = serializers.PrimaryKeyRelatedField(
        queryset=Lead.objects.all(), 
        source='lead', 
        write_only=True
    )

    category = ServiceCategoryMinimalSerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset = ServiceCategory.active_objects.all(),
        source = 'category',
        write_only = True
    )

    service = ServiceMinimalSerializer(read_only=True)
    service_id = serializers.PrimaryKeyRelatedField(
        queryset = Service.active_objects.all(),
        source ='service',
        write_only=True
    )

    customer = CustomerMinimalSerializer(read_only=True)
    customer_id = serializers.PrimaryKeyRelatedField(
        queryset = Customer.active_objects.all(),
        source = 'customer',
        write_only = True
    )

    partner = PartnerMinimalSerializer(read_only=True)
    partner_id = serializers.PrimaryKeyRelatedField(
        queryset = Partner.active_objects.all(),
        source = 'partner',
        write_only = True
    )

    class Meta:
        model = Project
        fields = [
            'id', 'slug', 'status', 'title', 'lead', 'lead_id', 
            'category', 'category_id', 'service', 'service_id',
            'customer', 'customer_id', 'partner', 'partner_id', 
            'drive_link', 'contact_person', 'contact_number',
            'start_date', 'deadline', 'end_date', 'site_location',
            'site_gps', 'site_requirements', 'site_complications',
            'site_feasibility', 'additional_info', 'project_value',
            'commission_amount', 'description'
        ]

# --------------------------------------------------
# PROJECT MINIMAL SERIALIZER
# --------------------------------------------------
class ProjectMinimalSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = Project
        fields = [
            'id', 'slug', 'title'
        ]

# --------------------------------------------------
# PROJECT DOR SERIALIZER
# --------------------------------------------------
class ProjectDORSerializer(RepMixin, serializers.ModelSerializer):
    project = PartnerMinimalSerializer(read_only=True)
    project_id = serializers.PrimaryKeyRelatedField(
        queryset=Project.objects.all(), 
        source='project', 
        write_only=True
    )

    class Meta:
        model = ProjectDOR
        fields = [
            'id', 'slug', 'project', 'project_id', 'date', 'report'
        ]

# --------------------------------------------------
# FOLLOWUP SERIALIZER
# --------------------------------------------------
class FollowupSerializer(RepMixin, serializers.ModelSerializer):
    lead = LeadMinimalSerializer(read_only=True)
    lead_id = serializers.PrimaryKeyRelatedField(
        queryset=Lead.objects.all(), 
        source='lead', 
        write_only=True
    )

    project = PartnerMinimalSerializer(read_only=True)
    project_id = serializers.PrimaryKeyRelatedField(
        queryset=Project.objects.all(), 
        source='project', 
        write_only=True
    )

    class Meta:
        model = Followup
        fields = [
            'id', 'slug', 'status', 'lead', 'lead_id', 
            'project', 'project_id', 'followup_date', 'response'
        ]

# --------------------------------------------------
# APPOINTMENT SERIALIZER
# --------------------------------------------------
class AppointmentSerializer(RepMixin, serializers.ModelSerializer):
    lead = LeadMinimalSerializer(read_only=True)
    lead_id = serializers.PrimaryKeyRelatedField(
        queryset=Lead.objects.all(), 
        source='lead', 
        write_only=True
    )

    project = PartnerMinimalSerializer(read_only=True)
    project_id = serializers.PrimaryKeyRelatedField(
        queryset=Project.objects.all(), 
        source='project', 
        write_only=True
    )

    class Meta:
        model = Appointment
        fields = [
            'id', 'slug', 'status', 'lead', 'lead_id', 
            'project', 'project_id', 'date', 'response'
        ]

# --------------------------------------------------
# WARRANTY SERIALIZER
# --------------------------------------------------
class WarrantySerializer(RepMixin, serializers.ModelSerializer):
    project = PartnerMinimalSerializer(read_only=True)
    project_id = serializers.PrimaryKeyRelatedField(
        queryset=Project.objects.all(), 
        source='project', 
        write_only=True
    )

    class Meta:
        model = Warranty
        fields = [
            'id', 'slug', 'status', 'project', 'project_id', 
            'type', 'from_date', 'to_date', 'item_name', 'serial_number', 'terms'
        ]

# --------------------------------------------------
# AMC SERIALIZER
# --------------------------------------------------
class AMCSerializer(RepMixin, serializers.ModelSerializer):
    project = PartnerMinimalSerializer(read_only=True)
    project_id = serializers.PrimaryKeyRelatedField(
        queryset=Project.objects.all(), 
        source='project', 
        write_only=True
    )

    class Meta:
        model = AMC
        fields = [
            'id', 'slug', 'status', 'project', 'project_id', 
            'from_date', 'to_date', 'duration', 'intervel_months', 'terms'
        ]

# --------------------------------------------------
# AMC MINIMAL SERIALIZER
# --------------------------------------------------
class AMCMinimalSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = AMC
        fields = [
            'id', 'slug', 'from_date', 'to_date', 'duration', 'intervel_months'
        ]

# --------------------------------------------------
# AMC VISIT SERIALIZER
# --------------------------------------------------
class AMCVisitSerializer(RepMixin, serializers.ModelSerializer):
    project = PartnerMinimalSerializer(read_only=True)
    project_id = serializers.PrimaryKeyRelatedField(
        queryset=Project.objects.all(), 
        source='project', 
        write_only=True
    )

    amc = AMCMinimalSerializer(read_only=True)
    amc_id = serializers.PrimaryKeyRelatedField(
        queryset = AMC.active_objects.all(),
        source = 'amc',
        write_only = True
    )

    class Meta:
        model = AMCVisit
        fields = [
            'id', 'slug', 'status', 'project', 'project_id', 'amc', 'amc_id',
            'visit_date', 'is_completed', 'completed_at', 'note'
        ]

# --------------------------------------------------
# SERVICE CALL SERIALIZER
# --------------------------------------------------
class ServiceCallSerializer(RepMixin, serializers.ModelSerializer):
    project = PartnerMinimalSerializer(read_only=True)
    project_id = serializers.PrimaryKeyRelatedField(
        queryset=Project.objects.all(), 
        source='project', 
        write_only=True
    )

    customer = CustomerMinimalSerializer(read_only=True)
    customer_id = serializers.PrimaryKeyRelatedField(
        queryset = Customer.active_objects.all(),
        source = 'customer',
        write_only = True
    )

    class Meta:
        model = ServiceCall
        fields = [
            'id', 'slug', 'status', 'project', 'project_id', 'customer', 'customer_id',
            'complaint_date', 'complaint', 'is_rectified', 'rectified_date', 'actual_issue', 'note'
        ]