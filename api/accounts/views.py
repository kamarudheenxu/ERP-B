from rest_framework import generics, status
from rest_framework.filters import OrderingFilter

from django_filters.rest_framework import DjangoFilterBackend

from accounts.models import BankAccount, TransactionCategory, Transaction

from core.utils import api_response
from core.functions import paginate_instances

from api.accounts.serializers import BankAccountSerializer, TransactionCategorySerializer, TransactionSerializer
from api.accounts.filters import BankAccountFilter, TransactionCategoryFilter, TransactionFilter

# --------------------------------------------------
# BANK ACCOUNT LIST & CREATE VIEW
# --------------------------------------------------
class BankAccountListView(generics.ListCreateAPIView):
    queryset = BankAccount.active_objects.all()
    serializer_class = BankAccountSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = BankAccountFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        bank_accounts = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Bank accounts retrieved successfully",
            data={
                "bank_accounts": bank_accounts,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Bank account created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Bank account creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# BANK ACCOUNT RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class BankAccountDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = BankAccount.active_objects.all()
    serializer_class = BankAccountSerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Bank account retrieved successfully",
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
                message="Bank account updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Bank account update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Bank account deleted successfully",
            status=status.HTTP_200_OK
        )

# --------------------------------------------------
# TRANSACTION CATEGORY LIST & CREATE VIEW
# --------------------------------------------------
class TransactionCategoryListView(generics.ListCreateAPIView):
    queryset = TransactionCategory.active_objects.all()
    serializer_class = TransactionCategorySerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = TransactionCategoryFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        transaction_categories = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Transaction categories retrieved successfully",
            data={
                "transaction_categories": transaction_categories,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Transaction category created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Transaction category creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# TRANSACTION CATEGORY RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class TransactionCategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = TransactionCategory.active_objects.all()
    serializer_class = TransactionCategorySerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Transaction category retrieved successfully",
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
                message="Transaction category updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Transaction category update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Transaction category deleted successfully",
            status=status.HTTP_200_OK
        )

# --------------------------------------------------
# TRANSACTION LIST & CREATE VIEW
# --------------------------------------------------
class TransactionListView(generics.ListCreateAPIView):
    queryset = Transaction.active_objects.all()
    serializer_class = TransactionSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = TransactionFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        transactions = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Transactions retrieved successfully",
            data={
                "transactions": transactions,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Transaction created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Transaction creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# TRANSACTION RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class TransactionDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Transaction.active_objects.all()
    serializer_class = TransactionSerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Transaction retrieved successfully",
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
                message="Transaction updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Transaction update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Transaction deleted successfully",
            status=status.HTTP_200_OK
        )