from django.contrib import admin
from accounts.models import BankAccount, TransactionCategory, Transaction

# --------------------------------------------------
# BANK ACCOUNT ADMIN
# --------------------------------------------------
@admin.register(BankAccount)
class BankAccountAdmin(admin.ModelAdmin):
    list_display = ('holder_name', 'bank_name', 'bank_branch', 'id', 'date_added', 'date_updated')
    search_fields = ('holder_name', 'bank_name', 'date_added', 'date_updated')
    list_filter = ('bank_name', 'date_added', 'date_updated')

# --------------------------------------------------
# TRANSACTION CATEGORY ADMIN
# --------------------------------------------------
@admin.register(TransactionCategory)
class TransactionCategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'type', 'id', 'date_added', 'date_updated')
    search_fields = ('title', 'type', 'date_added', 'date_updated')
    list_filter = ('type', 'date_added', 'date_updated')

# --------------------------------------------------
# TRANSACTION ADMIN
# --------------------------------------------------
@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('title', 'amount', 'type', 'category', 'id', 'date_added', 'date_updated')
    search_fields = ('title', 'amount', 'type', 'category', 'date_added', 'date_updated')
    list_filter = ('type', 'amount', 'category', 'date_added', 'date_updated')