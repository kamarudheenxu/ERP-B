from rest_framework import generics, status
from rest_framework.filters import OrderingFilter

from django_filters.rest_framework import DjangoFilterBackend

from services.models import ServiceCategory, Service, FormField, Stage

from core.utils import api_response
from core.functions import paginate_instances

from api.services.serializers import ServiceCategorySerializer, ServiceSerializer, FormFieldSerializer, StageSerializer
from api.services.filters import ServiceCategoryFilter, ServiceFilter, FormFieldFilter, StageFilter

# --------------------------------------------------
# SERVICE CATEGORY LIST & CREATE VIEW
# --------------------------------------------------
class ServiceCategoryListView(generics.ListCreateAPIView):
    queryset = ServiceCategory.active_objects.all()
    serializer_class = ServiceCategorySerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = ServiceCategoryFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        service_categries = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Service categories retrieved successfully",
            data={
                "service_categries": service_categries,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Service category created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Service category creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# SERVICE CATEGORY RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class ServiceCategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ServiceCategory.active_objects.all()
    serializer_class = ServiceCategorySerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Service category retrieved successfully",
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
                message="Service category updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Service category update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Service category deleted successfully",
            status=status.HTTP_200_OK
        )

# --------------------------------------------------
# SERVICE LIST & CREATE VIEW
# --------------------------------------------------
class ServiceListView(generics.ListCreateAPIView):
    queryset = Service.active_objects.all()
    serializer_class = ServiceSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = ServiceFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        services = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Service categories retrieved successfully",
            data={
                "services": services,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Service created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Service creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# SERVICE RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class ServiceDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Service.active_objects.all()
    serializer_class = ServiceSerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Service retrieved successfully",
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
                message="Service updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Service update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Service deleted successfully",
            status=status.HTTP_200_OK
        )

# --------------------------------------------------
# FORM FIELD LIST & CREATE VIEW
# --------------------------------------------------
class FormFieldListView(generics.ListCreateAPIView):
    queryset = FormField.active_objects.all()
    serializer_class = FormFieldSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = FormFieldFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        form_fields = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Form fields retrieved successfully",
            data={
                "form_fields": form_fields,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Form field created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Form field creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# FORM FIELD RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class FormFieldDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = FormField.active_objects.all()
    serializer_class = FormFieldSerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Form field retrieved successfully",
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
                message="Form field updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Form field update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Form field deleted successfully",
            status=status.HTTP_200_OK
        )

# --------------------------------------------------
# STAGE LIST & CREATE VIEW
# --------------------------------------------------
class StageListView(generics.ListCreateAPIView):
    queryset = Stage.active_objects.all()
    serializer_class = StageSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = StageFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        stages = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Stages retrieved successfully",
            data={
                "stages": stages,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Stage created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Stage creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# STAGE RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class StageDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Stage.active_objects.all()
    serializer_class = StageSerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="stage retrieved successfully",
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
                message="Stage updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Stage update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Stage deleted successfully",
            status=status.HTTP_200_OK
        )