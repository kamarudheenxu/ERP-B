from django.db.models import Q

from django_filters import rest_framework as filters

from workforce.models import Department, Designation, Employee

from core.choices import DefaultStatusChoices, EmployeeSalaryChoices

# --------------------------------------------------
# DEPARTMENT FILTER
# --------------------------------------------------
class DepartmentFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    status = filters.ChoiceFilter(choices=DefaultStatusChoices.choices)

    class Meta:
        model = Department
        fields = [
            'title', 'status'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(title__icontains=value)
        )

# --------------------------------------------------
# DESIGNATION FILTER
# --------------------------------------------------
class DesignationFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    status = filters.ChoiceFilter(choices=DefaultStatusChoices.choices)
    department = filters.ModelChoiceFilter(queryset=Department.active_objects.all())

    class Meta:
        model = Designation
        fields = [
            'title', 'status', 'department'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(title__icontains=value) |
            Q(department__title__icontains=value)
        )

# --------------------------------------------------
# EMPLOYEE FILTER
# --------------------------------------------------
class EmployeeFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    status = filters.ChoiceFilter(choices=DefaultStatusChoices.choices)
    salary_type = filters.ChoiceFilter(choices=EmployeeSalaryChoices.choices)
    department = filters.ModelChoiceFilter(queryset=Department.active_objects.all())
    designation = filters.ModelChoiceFilter(queryset=Designation.active_objects.all())

    class Meta:
        model = Employee
        fields = [
            'status', 'department'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(department__title__icontains=value) |
            Q(designation__title__icontains=value)
        )

# --------------------------------------------------
# SALARY FILTER
# --------------------------------------------------
class SalaryFilter(filters.FilterSet):
    search = filters.CharFilter(method='search_filter')
    employee = filters.ModelChoiceFilter(queryset=Employee.active_objects.all())

    class Meta:
        model = Employee
        fields = [
            'employee'
        ]

    def search_filter(self, queryset, name, value):
        return queryset.filter(
            Q(employee__user__first_name__icontains=value) |
            Q(employee__user__last_name__icontains=value)
        )