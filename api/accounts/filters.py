from django.db.models import Q

from django_filters import rest_framework as filters

from accounts.models import BankAccount, TransactionCategory, Transaction

from core.choices import TransactionTypeChoices

# --------------------------------------------------
# BAN ACCOUNT FILTER
# --------------------------------------------------
class BankAccountFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')

    class Meta:
        model = BankAccount
        fields = [
            'holder_name', 'bank_name', 'bank_branch',
            'ifsc_code', 'account_number'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(holder_name__icontains=value) |
            Q(bank_name__icontains=value) |
            Q(bank_branch__icontains=value) |
            Q(ifsc_code__icontains=value) |
            Q(account_number__icontains=value)
        )

# --------------------------------------------------
# TRANSACTION CATEGORY FILTER
# --------------------------------------------------
class TransactionCategoryFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    type = filters.ChoiceFilter(choices=TransactionTypeChoices.choices)

    class Meta:
        model = TransactionCategory
        fields = [
            'title', 'type'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(title__icontains=value)
        )

# --------------------------------------------------
# TRANSACTION FILTER
# --------------------------------------------------
class TransactionFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    type = filters.ChoiceFilter(choices=TransactionTypeChoices.choices)
    category = filters.ModelChoiceFilter(queryset=TransactionCategory.active_objects.all())
    bank = filters.ModelChoiceFilter(queryset=BankAccount.active_objects.all())

    class Meta:
        model = Transaction
        fields = [
            'title', 'type', 'category', 'bank'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(title__icontains=value) |
            Q(category__title__icontains=value) |
            Q(bank__bank_name__icontains=value)
        )