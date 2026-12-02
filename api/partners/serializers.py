from rest_framework import serializers

from customers.models import Partner

from core.mixins import RepMixin

# --------------------------------------------------
# PARTNER SERIALIZER
# --------------------------------------------------
class PartnerSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = Partner
        fields = [
            'id', 'slug', 'name', 'status', 'mobile', 
            'email', 'location', 'description'
        ]

# --------------------------------------------------
# PARTNER MINIMAL SERIALIZER
# --------------------------------------------------
class PartnerMinimalSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = Partner
        fields = [
            'id', 'slug', 'name'
        ]