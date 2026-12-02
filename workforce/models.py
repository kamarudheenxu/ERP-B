from django.db import models
from django.utils.translation import gettext as _

from core.models import BaseModel
from core.middlewares import RequestMiddleware
from core.models import save_data
from core.choices import DefaultStatusChoices, EmployeeSalaryChoices

from users.models import User

# --------------------------------------------------
# DEPARTMENT MODEL
# --------------------------------------------------
class Department(BaseModel):
    title = models.CharField(max_length=50)
    status = models.CharField(
        max_length=50,
        choices=DefaultStatusChoices.choices,
        default=DefaultStatusChoices.ACTIVE
    )
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _('Department')
        verbose_name_plural = _('Departments')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.title)

        super(Department, self).save(*args, **kwargs)

# --------------------------------------------------
# DESIGNATION MODEL
# --------------------------------------------------
class Designation(BaseModel):
    title = models.CharField(max_length=50)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    status = models.CharField(
        max_length=50,
        choices=DefaultStatusChoices.choices,
        default=DefaultStatusChoices.ACTIVE
    )
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _('Designation')
        verbose_name_plural = _('Designations')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.title)

        super(Designation, self).save(*args, **kwargs)

# --------------------------------------------------
# EMPLOYEE MODEL
# --------------------------------------------------
class Employee(BaseModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.CharField(
        max_length=50,
        choices=DefaultStatusChoices.choices,
        default=DefaultStatusChoices.ACTIVE
    )
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    designation = models.ForeignKey(Designation, on_delete=models.CASCADE)
    salary_type = models.CharField(
        max_length=25,
        choices=EmployeeSalaryChoices.choices,
        default=EmployeeSalaryChoices.MONTHLY
    )
    starting_salary = models.DecimalField(default=0, decimal_places=2, max_digits=6)

    def __str__(self):
        return self.user.get_full_name

    class Meta:
        verbose_name = _('Employee')
        verbose_name_plural = _('Employees')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.user.get_full_name)

        super(Employee, self).save(*args, **kwargs)


# --------------------------------------------------
# SALARY MODEL
# --------------------------------------------------
class Salary(BaseModel):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    effective_from = models.DateField()
    amount = models.DecimalField(decimal_places=2, max_digits=6)

    def __str__(self):
        return self.employee

    class Meta:
        verbose_name = _('Salary')
        verbose_name_plural = _('Salaries')
        ordering = ("-date_added",)

    def save(self, request=None, *args, **kwargs):
        request = RequestMiddleware(get_response=None)
        request = request.thread_local.current_request
        save_data(self, request, self.employee)

        super(Salary, self).save(*args, **kwargs)