from rest_framework import serializers

from sales.models import ServiceCategory, Service, FormField, Stage

from core.mixins import RepMixin

# --------------------------------------------------
# SERVICE CATEGORY SERIALIZER
# --------------------------------------------------
class ServiceCategorySerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = ServiceCategory
        fields = [
            'id', 'slug', 'title', 'status', 'description'
        ]

# --------------------------------------------------
# SERVICE CATEGORY MINIMAL SERIALIZER
# --------------------------------------------------
class ServiceCategoryMinimalSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = ServiceCategory
        fields = [
            'id', 'slug', 'title'
        ]

# --------------------------------------------------
# SERVICE SERIALIZER
# --------------------------------------------------
class ServiceSerializer(RepMixin, serializers.ModelSerializer):
    category = ServiceCategoryMinimalSerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        source = 'category',
        queryset = ServiceCategory.active_objects.all(),
        write_only = True
    )

    class Meta:
        model = Service
        fields = [
            'id', 'slug', 'title', 'status', 
            'category', 'category_id', 'description'
        ]

# --------------------------------------------------
# SERVICE MINIMAL SERIALIZER
# --------------------------------------------------
class ServiceMinimalSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = ServiceCategory
        fields = [
            'id', 'slug', 'title'
        ]

# --------------------------------------------------
# FORM FIELD SERIALIZER
# --------------------------------------------------
class FormFieldSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = FormField
        fields = [
            'id', 'slug', 'title', 'field_type', 'field_type',
            'options', 'validation', 'is_required', 'sort_order', 'service'
        ]

# --------------------------------------------------
# STAGE SERIALIZER
# --------------------------------------------------
class StageSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = Stage
        fields = [
            'id', 'slug', 'title', 'stage_type', 'sort_order', 'service'
        ]