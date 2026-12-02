from django.db import models
from django.utils.translation import gettext as _

from core.models import BaseModel
from core.middlewares import RequestMiddleware
from core.models import save_data
from core.choices import ServiceStatusChoices, FormTypeChoices, FormFieldTypeChoices, StageTypeChoices

# --------------------------------------------------
# SERVICE CATEGORY MODEL
# --------------------------------------------------
class ServiceCategory(BaseModel):
    title = models.CharField(max_length=50)
    status = models.CharField(
        max_length=50,
        choices=ServiceStatusChoices.choices,
        default=ServiceStatusChoices.ACTIVE
    )
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _('Service Category')
        verbose_name_plural = _('Service Categories')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.title)

        super(ServiceCategory, self).save(*args, **kwargs)

# --------------------------------------------------
# SERVICE MODEL
# --------------------------------------------------
class Service(BaseModel):
    title = models.CharField(max_length=50)
    category = models.ForeignKey(
        ServiceCategory, 
        on_delete=models.CASCADE, 
        related_name='services'
    )
    status = models.CharField(
        max_length=50,
        choices=ServiceStatusChoices.choices, 
        default=ServiceStatusChoices.ACTIVE
    )
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _('Service')
        verbose_name_plural = _('Services')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.title)

        super(Service, self).save(*args, **kwargs)

# --------------------------------------------------
# FORM FIELD MODEL
# --------------------------------------------------
class FormField(BaseModel):
    title = models.CharField(max_length=50)
    field_type = models.CharField(
        max_length=50,
        choices=FormFieldTypeChoices.choices,
        default=FormFieldTypeChoices.TEXT
    )
    form_type = models.CharField(
        max_length=50,
        choices=FormTypeChoices.choices
    )
    options = models.JSONField(blank=True, null=True)
    validation = models.JSONField(blank=True, null=True)
    is_required = models.BooleanField(default=False)
    sort_order = models.PositiveIntegerField(default=0)
    service = models.ForeignKey(
        Service, 
        on_delete=models.CASCADE, 
        related_name='form_fields'
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _('Form Field')
        verbose_name_plural = _('Form Fields')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.title)

        super(FormField, self).save(*args, **kwargs)

# --------------------------------------------------
# STAGE MODEL
# --------------------------------------------------
class Stage(BaseModel):
    title = models.CharField(max_length=50)
    stage_type = models.CharField(
        max_length=50,
        choices=StageTypeChoices.choices
    )
    sort_order = models.PositiveIntegerField(default=0)
    service = models.ForeignKey(
        Service, 
        on_delete=models.CASCADE, 
        related_name='stages'
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _('Stage')
        verbose_name_plural = _('Stages')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.title)

        super(Stage, self).save(*args, **kwargs)