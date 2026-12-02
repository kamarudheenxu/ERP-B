from rest_framework import generics, status
from rest_framework.filters import OrderingFilter

from django_filters.rest_framework import DjangoFilterBackend

from customers.models import Partner

from core.utils import api_response
from core.functions import paginate_instances

from api.partners.serializers import PartnerSerializer
from api.partners.filters import PartnerFilter

# --------------------------------------------------
# PARTNER LIST & CREATE VIEW
# --------------------------------------------------
class PartnerListView(generics.ListCreateAPIView):
    queryset = Partner.active_objects.all()
    serializer_class = PartnerSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = PartnerFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        partners = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Partners retrieved successfully",
            data={
                "partners": partners,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Partner created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Partner creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# PARTNER RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class PartnerDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Partner.active_objects.all()
    serializer_class = PartnerSerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Partner retrieved successfully",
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
                message="Partner updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Partner update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Partner deleted successfully",
            status=status.HTTP_200_OK
        )