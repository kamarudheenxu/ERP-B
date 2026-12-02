from django.db import models
from django.utils.translation import gettext as _

from core.models import BaseModel
from core.middlewares import RequestMiddleware
from core.models import save_data
from core.choices import DefaultStatusChoices, FollowupChoices, WarrantyTypeChoices

from sales.models import Lead
from services.models import ServiceCategory, Service, FormField, Stage
from customers.models import Customer, Partner

# --------------------------------------------------
# PROJECT MODEL
# --------------------------------------------------
class Project(BaseModel):
    title = models.CharField(max_length=50)
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE)
    category = models.ForeignKey(ServiceCategory, on_delete=models.CASCADE)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    status = models.CharField(max_length=50, choices=DefaultStatusChoices.choices)
    drive_link = models.TextField(null=True, blank=True)

    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    partner = models.ForeignKey(Partner, on_delete=models.CASCADE)

    contact_person = models.CharField(max_length=50, null=True, blank=True)
    contact_number = models.CharField(max_length=25, null=True, blank=True)
    start_date = models.DateField()
    deadline = models.DateField()
    end_date = models.DateField(null=True, blank=True)

    site_location = models.CharField(max_length=100, null=True, blank=True)
    site_gps = models.TextField(null=True, blank=True)
    site_requirements = models.TextField(null=True, blank=True)
    site_complications = models.TextField(null=True, blank=True)
    site_feasibility = models.TextField(null=True, blank=True)
    additional_info = models.TextField(null=True, blank=True)

    project_value = models.DecimalField(decimal_places=2, max_digits=6)
    commission_amount = models.DecimalField(decimal_places=2, max_digits=6)

    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return f'{self.customer} - {self.service}'

    class Meta:
        verbose_name = _('Project')
        verbose_name_plural = _('Projects')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.customer)

        super(Project, self).save(*args, **kwargs)

# --------------------------------------------------
# PROJECT FORM FIELD MODEL
# --------------------------------------------------
class ProjectFormField(BaseModel):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    form_field = models.ForeignKey(FormField, on_delete=models.CASCADE)
    value = models.TextField()

    def __str__(self):
        return f'{self.project} - {self.form_field}'

    class Meta:
        verbose_name = _('Project Form Field')
        verbose_name_plural = _('Project Form Fields')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.project)

        super(ProjectFormField, self).save(*args, **kwargs)

# --------------------------------------------------
# PROJECT STAGE MODEL
# --------------------------------------------------
class ProjectStage(BaseModel):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    stage = models.ForeignKey(Stage, on_delete=models.CASCADE)
    is_completed = models.BooleanField(default=False)
    date_completed = models.DateField(null=True, blank=True)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return f'{self.project} - {self.stage}'

    class Meta:
        verbose_name = _('Project Stage')
        verbose_name_plural = _('Project Stages')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.project)

        super(ProjectStage, self).save(*args, **kwargs)

# --------------------------------------------------
# PROJECT DOR MODEL
# --------------------------------------------------
class ProjectDOR(BaseModel):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    report = models.TextField()

    def __str__(self):
        return f'{self.project} - {self.date}'

    class Meta:
        verbose_name = _('Project DOR')
        verbose_name_plural = _('Project DORS')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.project)

        super(ProjectDOR, self).save(*args, **kwargs)

# --------------------------------------------------
# FOLLOWUP MODEL
# --------------------------------------------------
class Followup(BaseModel):
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, null=True, blank=True)
    project = models.ForeignKey(Project, on_delete=models.CASCADE, null=True, blank=True)
    followup_date = models.DateField()
    status = models.CharField(
        max_length=50,
        choices=FollowupChoices.choices,
        default=FollowupChoices.PENDING
    )
    response = models.TextField()

    def __str__(self):
        return f'{self.project} - {self.followup_date}'

    class Meta:
        verbose_name = _('Followup')
        verbose_name_plural = _('Followups')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.project)

        super(Followup, self).save(*args, **kwargs)

# --------------------------------------------------
# APPOINTMENT MODEL
# --------------------------------------------------
class Appointment(BaseModel):
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, null=True, blank=True)
    project = models.ForeignKey(Project, on_delete=models.CASCADE, null=True, blank=True)
    date = models.DateField()
    status = models.CharField(
        max_length=50,
        choices=FollowupChoices.choices,
        default=FollowupChoices.PENDING
    )
    response = models.TextField()

    def __str__(self):
        return f'{self.project} - {self.date}'

    class Meta:
        verbose_name = _('Appointment')
        verbose_name_plural = _('Appointments')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.project)

        super(Appointment, self).save(*args, **kwargs)

# --------------------------------------------------
# WARRANTY MODEL
# --------------------------------------------------
class Warranty(BaseModel):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    type = models.CharField(
        max_length=100,
        choices=WarrantyTypeChoices.choices
    )
    from_date = models.DateField()
    to_date = models.DateField()
    item_name = models.CharField(max_length=100)
    serial_number = models.CharField(max_length=100, null=True, blank=True)
    terms = models.TextField()

    def __str__(self):
        return f'{self.project} - {self.item_name}'

    class Meta:
        verbose_name = _('Warrenty')
        verbose_name_plural = _('Warrenty')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.item_name)

        super(Warranty, self).save(*args, **kwargs)

# --------------------------------------------------
# AMC MODEL
# --------------------------------------------------
class AMC(BaseModel):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    from_date = models.DateField()
    to_date = models.DateField()
    duration = models.IntegerField(default=1)
    intervel_months = models.IntegerField(default=3)
    terms = models.TextField(null=True, blank=True)

    def __str__(self):
        return f'{self.project} - {self.from_date} - {self.to_date}'

    class Meta:
        verbose_name = _('AMC')
        verbose_name_plural = _('AMCS')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.project)

        super(AMC, self).save(*args, **kwargs)

# --------------------------------------------------
# AMC VISIT MODEL
# --------------------------------------------------
class AMCVisit(BaseModel):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    amc = models.ForeignKey(AMC, on_delete=models.CASCADE)
    visit_date = models.DateField()
    is_completed = models.BooleanField(default=False)
    completed_at = models.DateField(null=True, blank=True)
    note = models.TextField(null=True, blank=True)

    def __str__(self):
        return f'{self.project} - {self.visit_date}'

    class Meta:
        verbose_name = _('AMC Visit')
        verbose_name_plural = _('AMC Visits')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.project)

        super(AMCVisit, self).save(*args, **kwargs)

# --------------------------------------------------
# SERVICE CALL MODEL
# --------------------------------------------------
class ServiceCall(BaseModel):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, null=True, blank=True)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    status = models.CharField(
        max_length=50,
        choices=DefaultStatusChoices.choices,
        default=DefaultStatusChoices.ACTIVE
    )
    complaint_date = models.DateField()
    complaint = models.TextField()
    is_rectified = models.BooleanField(default=False)
    rectified_date = models.DateField(null=True, blank=True)
    actual_issue = models.TextField(null=True, blank=True)
    note = models.TextField(null=True, blank=True)

    def __str__(self):
        return f'{self.project} - {self.complaint_date}'

    class Meta:
        verbose_name = _('Service Call')
        verbose_name_plural = _('Service Calls')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.project)

        super(ServiceCall, self).save(*args, **kwargs)