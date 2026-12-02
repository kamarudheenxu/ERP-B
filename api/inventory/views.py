from rest_framework import generics, status
from rest_framework.filters import OrderingFilter

from django_filters.rest_framework import DjangoFilterBackend

from inventory.models import Vendor, Material, InventoryIN, InventoryOut

from core.utils import api_response
from core.functions import paginate_instances

from api.inventory.serializers import VendorSerializer, MaterialSerializer, InventoryINSerializer, InventoryOutSerializer
from api.inventory.filters import VendorFilter, MaterialFilter, InventoryINFilter, InventoryOutFilter

# --------------------------------------------------
# VENDOR LIST & CREATE VIEW
# --------------------------------------------------
class VendorListView(generics.ListCreateAPIView):
    queryset = Vendor.active_objects.all()
    serializer_class = VendorSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = VendorFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        vendors = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Vendors retrieved successfully",
            data={
                "vendors": vendors,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Vendor created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Vendor creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# VENDOR RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class VendorDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Vendor.active_objects.all()
    serializer_class = VendorSerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Vendor retrieved successfully",
            data=serializer.data,
            status=status.HTTP_200_OK
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Vendor updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Vendor update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Vendor deleted successfully",
            status=status.HTTP_200_OK
        )

# --------------------------------------------------
# MATERIAL LIST & CREATE VIEW
# --------------------------------------------------
class MaterialListView(generics.ListCreateAPIView):
    queryset = Material.active_objects.all()
    serializer_class = MaterialSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = MaterialFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        materials = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Materials retrieved successfully",
            data={
                "materials": materials,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Material created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Material creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# MATERIAL RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class MaterialDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Material.active_objects.all()
    serializer_class = MaterialSerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Material retrieved successfully",
            data=serializer.data,
            status=status.HTTP_200_OK
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Material updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Material update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Material deleted successfully",
            status=status.HTTP_200_OK
        )

# --------------------------------------------------
# INVENTORY IN LIST & CREATE VIEW
# --------------------------------------------------
class InventoryINListView(generics.ListCreateAPIView):
    queryset = InventoryIN.active_objects.all()
    serializer_class = InventoryINSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = InventoryINFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        inventory_in = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Inventory in retrieved successfully",
            data={
                "inventory_in": inventory_in,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Inventory in created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Inventory in creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# INVENTORY IN RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class InventoryINDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = InventoryIN.active_objects.all()
    serializer_class = InventoryINSerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Inventory in retrieved successfully",
            data=serializer.data,
            status=status.HTTP_200_OK
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Inventory in updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Inventory in update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Inventory in deleted successfully",
            status=status.HTTP_200_OK
        )

# --------------------------------------------------
# INVENTORY OUT LIST & CREATE VIEW
# --------------------------------------------------
class InventoryOutListView(generics.ListCreateAPIView):
    queryset = InventoryOut.active_objects.all()
    serializer_class = InventoryOutSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = InventoryOutFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        inventory_out = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Inventory out retrieved successfully",
            data={
                "inventory_out": inventory_out,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Inventory out created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Inventory out creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# INVENTORY OUT RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class InventoryOutDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = InventoryOut.active_objects.all()
    serializer_class = InventoryOutSerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Inventory out retrieved successfully",
            data=serializer.data,
            status=status.HTTP_200_OK
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Inventory out updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Inventory out update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Inventory out deleted successfully",
            status=status.HTTP_200_OK
        )