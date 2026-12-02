from django.db import models
from django.utils.translation import gettext as _

from core.models import BaseModel
from core.middlewares import RequestMiddleware
from core.models import save_data
from core.choices import DefaultStatusChoices, CampaignPlatformChoices, EnquiryStatusChoices, LeadStatusChoices

from services.models import ServiceCategory, Service, FormField, Stage
from customers.models import Partner

# --------------------------------------------------
# CAMPAIGN MODEL
# --------------------------------------------------
class Campaign(BaseModel):
    title = models.CharField(max_length=50)
    status = models.CharField(max_length=50, choices=DefaultStatusChoices.choices)
    platform = models.CharField(max_length=50, choices=CampaignPlatformChoices.choices)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return f'{self.title} - {self.platform}'

    class Meta:
        verbose_name = _('Campaign')
        verbose_name_plural = _('Campaigns')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.title)

        super(Campaign, self).save(*args, **kwargs)

# --------------------------------------------------
# ENQUIRY MODEL
# --------------------------------------------------
class Enquiry(BaseModel):
    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=25)
    location = models.CharField(max_length=50)

    status = models.CharField(max_length=50, choices=EnquiryStatusChoices.choices)
    is_converted = models.BooleanField(default=False)
    action_date = models.DateField(null=True, blank=True)
    is_lost = models.BooleanField(default=False)
    lost_reason = models.TextField(null=True)

    category = models.ForeignKey(ServiceCategory, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)

    note = models.TextField(blank=True, null=True)

    def __str__(self):
        return f'{self.name} - {self.location}'

    class Meta:
        verbose_name = _('Enquiry')
        verbose_name_plural = _('Enquiries')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.name)

        super(Enquiry, self).save(*args, **kwargs)

# --------------------------------------------------
# LEAD MODEL
# --------------------------------------------------
class Lead(BaseModel):
    enquiry = models.ForeignKey(Enquiry, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    mobile = models.CharField(max_length=25)
    location = models.CharField(max_length=50)

    status = models.CharField(max_length=50, choices=LeadStatusChoices.choices)
    is_converted = models.BooleanField(default=False)
    action_date = models.DateField(null=True, blank=True)
    is_lost = models.BooleanField(default=False)
    lost_reason = models.TextField(null=True)

    partner = models.ForeignKey(Partner, on_delete=models.CASCADE)
    category = models.ForeignKey(ServiceCategory, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)

    note = models.TextField(blank=True, null=True)

    def __str__(self):
        return f'{self.name} - {self.location}'

    class Meta:
        verbose_name = _('Lead')
        verbose_name_plural = _('Leads')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.name)

        super(Lead, self).save(*args, **kwargs)

# --------------------------------------------------
# LEAD FORM FIELD MODEL
# --------------------------------------------------
class LeadFormField(BaseModel):
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE)
    form_field = models.ForeignKey(FormField, on_delete=models.CASCADE)
    value = models.TextField()

    def __str__(self):
        return f'{self.lead} - {self.form_field}'

    class Meta:
        verbose_name = _('Lead Form Field')
        verbose_name_plural = _('Lead Form Fields')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.lead)

        super(LeadFormField, self).save(*args, **kwargs)

# --------------------------------------------------
# LEAD STAGE MODEL
# --------------------------------------------------
class LeadStage(BaseModel):
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE)
    stage = models.ForeignKey(Stage, on_delete=models.CASCADE)
    is_completed = models.BooleanField(default=False)
    date_completed = models.DateField(null=True, blank=True)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return f'{self.lead} - {self.stage}'

    class Meta:
        verbose_name = _('Lead Stage')
        verbose_name_plural = _('Lead Stages')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.lead)

        super(LeadStage, self).save(*args, **kwargs)