from django.db import models
from django.utils.translation import gettext as _

from core.models import BaseModel
from core.middlewares import RequestMiddleware
from core.models import save_data
from core.choices import DefaultStatusChoices

# --------------------------------------------------
# CUSTOMER MODEL
# --------------------------------------------------
class Customer(BaseModel):
    name = models.CharField(max_length=50)
    mobile = models.CharField(max_length=25)
    email = models.CharField(max_length=50)
    location = models.CharField(max_length=50)
    status = models.CharField(
        max_length=25, 
        choices=DefaultStatusChoices.choices, 
        default=DefaultStatusChoices.ACTIVE
    )
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return (self.name)

    class Meta:
        verbose_name = _('Customer')
        verbose_name_plural = _('Customers')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.name)

        super(Customer, self).save(*args, **kwargs)

# --------------------------------------------------
# PARTNER MODEL
# --------------------------------------------------
class Partner(BaseModel):
    name = models.CharField(max_length=50)
    mobile = models.CharField(max_length=25)
    email = models.CharField(max_length=50)
    location = models.CharField(max_length=50)
    status = models.CharField(
        max_length=25, 
        choices=DefaultStatusChoices.choices, 
        default=DefaultStatusChoices.ACTIVE
    )
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return (self.name)

    class Meta:
        verbose_name = _('Partner')
        verbose_name_plural = _('Partners')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.name)

        super(Partner, self).save(*args, **kwargs)