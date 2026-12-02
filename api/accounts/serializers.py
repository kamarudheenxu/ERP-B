from rest_framework import serializers

from accounts.models import BankAccount, TransactionCategory, Transaction

from core.mixins import RepMixin

# --------------------------------------------------
# BANK ACCOUNT SERIALIZER
# --------------------------------------------------
class BankAccountSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = BankAccount
        fields = [
            'id', 'slug', 'holder_name', 'bank_name', 'bank_branch', 
            'ifsc_code', 'account_number', 'description'
        ]

# --------------------------------------------------
# BANK ACCOUNT MINIMAL SERIALIZER
# --------------------------------------------------
class BankAccountMinimalSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = BankAccount
        fields = [
            'id', 'slug', 'bank_name', 'account_number'
        ]

# --------------------------------------------------
# TRANSACTION CATEGORY SERIALIZER
# --------------------------------------------------
class TransactionCategorySerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = TransactionCategory
        fields = [
            'id', 'slug', 'title', 'type', 'description'
        ]

# --------------------------------------------------
# TRANSACTION CATEGORY MINIMAL SERIALIZER
# --------------------------------------------------
class TransactionCategoryMinimalSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = TransactionCategory
        fields = [
            'id', 'slug', 'title'
        ]

# --------------------------------------------------
# TRANSACTION SERIALIZER
# --------------------------------------------------
class TransactionSerializer(RepMixin, serializers.ModelSerializer):
    category = TransactionCategorySerializer(read_only = True)
    category_id = serializers.PrimaryKeyRelatedField(
        source = 'category',
        queryset = TransactionCategory.active_objects.all(),
        write_only = True,
    )

    bank = BankAccountMinimalSerializer(read_only=True)
    bank_id = serializers.PrimaryKeyRelatedField(
        source = 'bank',
        queryset = BankAccount.active_objects.all(),
        write_only = True,
    )

    class Meta:
        model = Transaction
        fields = [
            'id', 'slug', 'title', 'type', 'amount', 'category_id',
            'category', 'bank', 'bank_id', 'description'
        ]