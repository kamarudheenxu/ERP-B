from django.db import models
from django.utils.translation import gettext as _

from core.models import BaseModel
from core.middlewares import RequestMiddleware
from core.models import save_data
from core.choices import DefaultStatusChoices

from projects.models import Project

# --------------------------------------------------
# VENDOR MODEL
# --------------------------------------------------
class Vendor(BaseModel):
    name = models.CharField(max_length=50)
    status = models.CharField(
        max_length=50,
        choices=DefaultStatusChoices.choices,
        default=DefaultStatusChoices.ACTIVE
    )
    mobile = models.CharField(max_length=25)
    email = models.EmailField()
    location = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return f'{self.name} - {self.location}'

    class Meta:
        verbose_name = _('Vendor')
        verbose_name_plural = _('Vendors')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.name)

        super(Vendor, self).save(*args, **kwargs)

# --------------------------------------------------
# MATERIAL MODEL
# --------------------------------------------------
class Material(BaseModel):
    name = models.CharField(max_length=50)
    unit = models.CharField(max_length=50)
    stock = models.IntegerField(default=0)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = _('Material')
        verbose_name_plural = _('Material')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.name)

        super(Material, self).save(*args, **kwargs)

# --------------------------------------------------
# INVENTORY IN MODEL
# --------------------------------------------------
class InventoryIN(BaseModel):
    material = models.ForeignKey(Material, on_delete=models.CASCADE)
    vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE)
    date = models.DateField()
    quantity = models.IntegerField(default=0)
    unit_price = models.DecimalField(decimal_places=2, max_digits=6)
    total_amount = models.DecimalField(decimal_places=2, max_digits=6)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.material

    class Meta:
        verbose_name = _('Material IN')
        verbose_name_plural = _('Material IN')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.material)

        super(InventoryIN, self).save(*args, **kwargs)

# --------------------------------------------------
# INVENTORY OUT MODEL
# --------------------------------------------------
class InventoryOut(BaseModel):
    material = models.ForeignKey(Material, on_delete=models.CASCADE)
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    date = models.DateField()
    quantity = models.IntegerField(default=0)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.material

    class Meta:
        verbose_name = _('Material Out')
        verbose_name_plural = _('Material Out')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.material)

        super(InventoryOut, self).save(*args, **kwargs)