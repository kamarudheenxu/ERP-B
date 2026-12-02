from rest_framework import serializers

from services.models import ServiceCategory, Service, FormField, Stage
from sales.models import Campaign, Enquiry, Lead, LeadFormField, LeadStage
from customers.models import Partner

from core.mixins import RepMixin

from api.services.serializers import ServiceCategoryMinimalSerializer, ServiceMinimalSerializer, FormFieldSerializer, StageSerializer
from api.partners.serializers import PartnerMinimalSerializer

# --------------------------------------------------
# CAMPAIGN SERIALIZER
# --------------------------------------------------
class CampaignSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = Campaign
        fields = [
            'id', 'slug', 'title', 'status', 'platform', 
            'start_date', 'end_date', 'description'
        ]

# --------------------------------------------------
# CAMPAIGN MINIMAL SERIALIZER
# --------------------------------------------------
class CampaignMinimalSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = Campaign
        fields = [
            'id', 'slug', 'title'
        ]

# --------------------------------------------------
# ENQUIRY SERIALIZER
# --------------------------------------------------
class EnquirySerializer(RepMixin, serializers.ModelSerializer):
    category = ServiceCategoryMinimalSerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        source = 'category',
        queryset = ServiceCategory.active_objects.all(),
        write_only = True
    )

    service = ServiceMinimalSerializer(read_only=True)
    service_id = serializers.PrimaryKeyRelatedField(
        source = 'service',
        queryset = Service.active_objects.all(),
        write_only = True
    )

    class Meta:
        model = Enquiry
        fields = [
            'id', 'slug', 'name', 'status', 'mobile', 'location',
            'is_converted', 'action_date', 'is_lost', 'lost_reason',
            'category', 'category_id', 'service', 'service_id', 'note'
        ]

# --------------------------------------------------
# ENQUIRY MINIMAL SERIALIZER
# --------------------------------------------------
class EnquiryMinimalSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = Enquiry
        fields = [
            'id', 'slug', 'name', 'mobile', 'location'
        ]

# --------------------------------------------------
# LEAD SERIALIZER
# --------------------------------------------------
class LeadSerializer(RepMixin, serializers.ModelSerializer):
    enquiry = EnquiryMinimalSerializer(read_only=True)
    enquiry_id = serializers.PrimaryKeyRelatedField(
        source = 'enquiry',
        queryset = Enquiry.active_objects.all(),
        write_only = True
    )

    category = ServiceCategoryMinimalSerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        source = 'category',
        queryset = ServiceCategory.active_objects.all(),
        write_only = True
    )

    service = ServiceMinimalSerializer(read_only=True)
    service_id = serializers.PrimaryKeyRelatedField(
        source = 'service',
        queryset = Service.active_objects.all(),
        write_only = True
    )

    partner = PartnerMinimalSerializer(read_only=True)
    partner_id = serializers.PrimaryKeyRelatedField(
        source = 'partner',
        queryset = Partner.active_objects.all(),
        write_only = True
    )

    class Meta:
        model = Lead
        fields = [
            'id', 'slug', 'name', 'status', 'mobile', 'location',
            'is_converted', 'action_date', 'is_lost', 'lost_reason',
            'category', 'category_id', 'service', 'service_id',
            'partner', 'partner_id', 'note'
        ]

# --------------------------------------------------
# LEAD MINIMAL SERIALIZER
# --------------------------------------------------
class LeadMinimalSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = Lead
        fields = [
            'id', 'slug', 'name', 'mobile', 'location'
        ]

# --------------------------------------------------
# LEAD FORM FIELD SERIALIZER
# --------------------------------------------------
class LeadFormFieldSerializer(RepMixin, serializers.ModelSerializer):
    lead = LeadMinimalSerializer(read_only=True)
    lead_id = serializers.PrimaryKeyRelatedField(
        source = 'lead',
        queryset = Lead.active_objects.all(),
        write_only = True
    )

    form_field = FormFieldSerializer(read_only=True)
    form_field_id = serializers.PrimaryKeyRelatedField(
        source = 'form_field',
        queryset = FormField.active_objects.all(),
        write_only = True
    )

    class Meta:
        model = LeadFormField
        fields = [
            'id', 'slug', 'lead', 'lead_id', 
            'form_field', 'form_field_id', 'value'
        ]

# --------------------------------------------------
# LEAD STAGE SERIALIZER
# --------------------------------------------------
class LeadStageSerializer(RepMixin, serializers.ModelSerializer):
    lead = LeadMinimalSerializer(read_only=True)
    lead_id = serializers.PrimaryKeyRelatedField(
        source = 'lead',
        queryset = Lead.active_objects.all(),
        write_only = True
    )

    stage = StageSerializer(read_only=True)
    stage_id = serializers.PrimaryKeyRelatedField(
        source = 'stage',
        queryset = Stage.active_objects.all(),
        write_only = True
    )

    class Meta:
        model = LeadStage
        fields = [
            'id', 'slug', 'lead', 'lead_id', 'stage', 'stage_id', 
            'is_completed', 'date_completed', 'description'
        ]