from rest_framework import serializers

from customers.models import Customer

from core.mixins import RepMixin

# --------------------------------------------------
# CUSTOMER SERIALIZER
# --------------------------------------------------
class CustomerSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = Customer
        fields = [
            'id', 'slug', 'name', 'status', 'mobile', 
            'email', 'location', 'description'
        ]

# --------------------------------------------------
# CUSTOMER MINIMAL SERIALIZER
# --------------------------------------------------
class CustomerMinimalSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = Customer
        fields = [
            'id', 'slug', 'name'
        ]