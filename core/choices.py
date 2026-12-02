from django.db import models
from django.utils.translation import gettext_lazy as _

class ModuleStatusChoices(models.TextChoices):
    ACTIVE = 'active', _('Active')
    INACTIVE = 'inactive', _('Inactive')

class DefaultStatusChoices(models.TextChoices):
    ACTIVE = 'active', _('Active')
    INACTIVE = 'inactive', _('Inactive')

class TransactionTypeChoices(models.TextChoices):
    INCOME = 'income', _('Income')
    EXPENSE = 'expense', _('Expense')

class ServiceStatusChoices(models.TextChoices):
    ACTIVE = 'active', _('Active')
    INACTIVE = 'inactive', _('Inactive')

class FormFieldTypeChoices(models.TextChoices):
    TEXT = 'text', _('Text')
    NUMBER = 'number', _('Number')
    DATE = 'date', _('Date')
    EMAIL = 'email', _('Email')
    PASSWORD = 'password', _('Password')
    SELECT = 'select', _('Select')
    RADIO = 'radio', _('Radio')
    CHECKBOX = 'checkbox', _('Checkbox')
    TEXTAREA = 'textarea', _('Textarea')

class FormTypeChoices(models.TextChoices):
    LEAD = 'lead', _('Lead')
    PROJECT = 'project', _('Project')

class StageTypeChoices(models.TextChoices):
    LEAD = 'lead', _('Lead')
    PROJECT = 'project', _('Project')

class EmployeeSalaryChoices(models.TextChoices):
    DAILY = 'daily', _('Daily')
    MONTHLY = 'monthly', _('Monthly')
    PROJECT = 'project', _('Project')

class CampaignPlatformChoices(models.TextChoices):
    META = 'meta', _('Meta')
    GOOGLE = 'google', _('Google')

class EnquiryStatusChoices(models.TextChoices):
    NEW_ENQUIRY = 'new_enquiry', _('New Enquiry')
    CONTACT_ATTEMPTED = 'contact_attempted', _('Contact Attempted')
    CONTACTED = 'contacted', _('Contact Attempted')
    INTERESTED = 'interested', _('Interested')
    NOT_INTERESTED = 'not_interested', _('Not Interested')
    SERVICE_EXPLAINED = 'service_explained', _('Service Explained')
    QUALIFIED = 'qualified', _('Qualified')
    QUOTATION_SEND = 'quotation_send', _('Quotation Send')
    FOLLOWUP = 'followup', _('Followup')
    CLOSED_WON = 'closed_won', _('Closed Won')
    CLOSED_LOST = 'closed_lost', _('Closed Lost')

class LeadStatusChoices(models.TextChoices):
    NEW_LEAD = 'new_lead', _('New Lead')
    LEAD_CONVERTED = 'lead_converted', _('Lead Converted')
    LEAD_LOST = 'lead_lost', _('Lead Lost')

class FollowupChoices(models.TextChoices):
    PENDING = 'pending', _('Pending')
    COMPLETED = 'completed', _('Completed')
    NO_RESPONSE = 'no_response', _('No Response')
    POSTPONED = 'postponed', _('Postponed')

class WarrantyTypeChoices(models.TextChoices):
    SERVICE = 'service', _('Service')
    PRODUCT = 'product', _('Product')