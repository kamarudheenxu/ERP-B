from django.db import models
from django.utils.translation import gettext as _

from core.models import BaseModel
from core.middlewares import RequestMiddleware
from core.models import save_data
from core.choices import TransactionTypeChoices

# --------------------------------------------------
# BANK ACCOUNT MODEL
# --------------------------------------------------
class BankAccount(BaseModel):
    holder_name = models.CharField(max_length=50)
    bank_name = models.CharField(max_length=50)
    bank_branch = models.CharField(max_length=50)
    ifsc_code = models.CharField(max_length=50)
    account_number = models.CharField(max_length=50)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return f'{self.holder_name} - {self.bank_name}'

    class Meta:
        verbose_name = _('Bank Account')
        verbose_name_plural = _('Bank Accounts')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.title)

        super(BankAccount, self).save(*args, **kwargs)

# --------------------------------------------------
# TRANSACTION CATEGORY MODEL
# --------------------------------------------------
class TransactionCategory(BaseModel):
    title = models.CharField(max_length=50)
    type = models.CharField(max_length=50, choices=TransactionTypeChoices.choices)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _('Transaction Category')
        verbose_name_plural = _('Transaction Categories')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.title)

        super(TransactionCategory, self).save(*args, **kwargs)

# --------------------------------------------------
# TRANSACTION MODEL
# --------------------------------------------------
class Transaction(BaseModel):
    title = models.CharField(max_length=50)
    type = models.CharField(max_length=50, choices=TransactionTypeChoices.choices)
    category = models.ForeignKey(TransactionCategory, on_delete=models.CASCADE)
    bank = models.ForeignKey(BankAccount, on_delete=models.CASCADE)
    amount = models.DecimalField(decimal_places=2, max_digits=6)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _('Transaction')
        verbose_name_plural = _('Transactions')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.title)

        super(Transaction, self).save(*args, **kwargs)