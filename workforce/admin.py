from django.contrib import admin
from workforce.models import Department, Designation, Employee, Salary

# --------------------------------------------------
# DEPARTMENT ADMIN
# --------------------------------------------------
@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'description', 'id', 'date_added', 'date_updated')
    search_fields = ('title', 'status', 'date_added', 'date_updated')
    list_filter = ('status', 'date_added', 'date_updated')

# --------------------------------------------------
# DESIGNATION ADMIN
# --------------------------------------------------
@admin.register(Designation)
class DesignationAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'department', 'description', 'id', 'date_added', 'date_updated')
    search_fields = ('title', 'status', 'department', 'date_added', 'date_updated')
    list_filter = ('status', 'department', 'date_added', 'date_updated')

# --------------------------------------------------
# EMPLOYEE ADMIN
# --------------------------------------------------
@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ('user', 'status', 'department', 'designation', 'id', 'date_added', 'date_updated')
    search_fields = ('user', 'status', 'department', 'designation', 'date_added', 'date_updated')
    list_filter = ('status', 'department', 'designation', 'date_added', 'date_updated')

# --------------------------------------------------
# SALARY ADMIN
# --------------------------------------------------
@admin.register(Salary)
class SalaryAdmin(admin.ModelAdmin):
    list_display = ('employee', 'effective_from', 'amount')
    search_fields = ('employee', 'effective_from', 'amount')
    list_filter = ('employee', 'effective_from', 'amount')