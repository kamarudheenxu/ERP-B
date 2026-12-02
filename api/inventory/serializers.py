from rest_framework import serializers

from inventory.models import Vendor, Material, InventoryIN, InventoryOut
from projects.models import Project

from core.mixins import RepMixin

# --------------------------------------------------
# VENDOR SERIALIZER
# --------------------------------------------------
class VendorSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = Vendor
        fields = [
            'id', 'slug', 'name', 'status', 'mobile', 
            'email', 'location', 'description'
        ]

# --------------------------------------------------
# VENDOR MINIMAL SERIALIZER
# --------------------------------------------------
class VendorMinimalSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = Vendor
        fields = [
            'id', 'slug', 'name'
        ]

# --------------------------------------------------
# MATERIAL SERIALIZER
# --------------------------------------------------
class MaterialSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = Material
        fields = [
            'id', 'slug', 'name', 'unit', 'stock', 'description'
        ]

# --------------------------------------------------
# MATERIAL MINIMAL SERIALIZER
# --------------------------------------------------
class MaterialMinimalSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = Material
        fields = [
            'id', 'slug', 'name'
        ]

# --------------------------------------------------
# INVENTORY IN SERIALIZER
# --------------------------------------------------
class InventoryINSerializer(RepMixin, serializers.ModelSerializer):
    material = MaterialMinimalSerializer(read_only=True)
    material_id = serializers.PrimaryKeyRelatedField(
        source = 'material',
        queryset = Material.active_objects.all(),
        write_only = True
    )

    vendor = VendorMinimalSerializer(read_only=True)
    vendor_id = serializers.PrimaryKeyRelatedField(
        source = 'vendor',
        queryset = Vendor.active_objects.all(),
        write_only = True
    )

    class Meta:
        model = InventoryIN
        fields = [
            'id', 'slug', 'name', 'material', 'material_id',
            'vendor', 'vendor_id', 'date', 'quantity', 
            'unit_price', 'total_amount', 'description'
        ]

# --------------------------------------------------
# INVENTORY OUT SERIALIZER
# --------------------------------------------------
class InventoryOutSerializer(RepMixin, serializers.ModelSerializer):
    material = MaterialMinimalSerializer(read_only=True)
    material_id = serializers.PrimaryKeyRelatedField(
        source = 'material',
        queryset = Material.active_objects.all(),
        write_only = True
    )

    project = ProjectMinimalSerializer(read_only=True)
    project_id = serializers.PrimaryKeyRelatedField(
        source = 'project',
        queryset = Project.active_objects.all(),
        write_only = True
    )

    class Meta:
        model = InventoryOut
        fields = [
            'id', 'slug', 'name', 'material', 'material_id',
            'project', 'project_id', 'date', 'quantity', 'description'
        ]