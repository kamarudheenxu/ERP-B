from rest_framework import generics, status
from rest_framework.filters import OrderingFilter

from django_filters.rest_framework import DjangoFilterBackend

from customers.models import Customer

from core.utils import api_response
from core.functions import paginate_instances

from api.customers.serializers import CustomerSerializer
from api.customers.filters import CustomerFilter

# --------------------------------------------------
# CUSTOMER LIST & CREATE VIEW
# --------------------------------------------------
class CustomerListView(generics.ListCreateAPIView):
    queryset = Customer.active_objects.all()
    serializer_class = CustomerSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = CustomerFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        customers = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Customers retrieved successfully",
            data={
                "customers": customers,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Customer created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Customer creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# CUSTOMER RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class CustomerDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Customer.active_objects.all()
    serializer_class = CustomerSerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Customer retrieved successfully",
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
                message="Customer updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Customer update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Customer deleted successfully",
            status=status.HTTP_200_OK
        )