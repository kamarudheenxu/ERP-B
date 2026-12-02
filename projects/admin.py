from django.contrib import admin
from projects.models import Project, ProjectFormField, ProjectStage, ProjectDOR, Followup, Appointment, Warranty, AMC, AMCVisit, ServiceCall

# --------------------------------------------------
# PROJECT ADMIN
# --------------------------------------------------
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'status', 'category', 'service', 'start_date', 'deadline', 'end_date', 'site_location')
    search_fields = ('title', 'status', 'category', 'service', 'start_date', 'deadline', 'end_date', 'site_location')
    list_filter = ('status', 'category', 'service', 'start_date', 'deadline', 'end_date')

# --------------------------------------------------
# PROJECT FORM FIELD ADMIN
# --------------------------------------------------
@admin.register(ProjectFormField)
class ProjectFormFieldAdmin(admin.ModelAdmin):
    list_display = ('project', 'form_field', 'value')
    search_fields = ('project', 'form_field', 'value')
    list_filter = ('project', 'form_field',)

# --------------------------------------------------
# PROJECT STAGE ADMIN
# --------------------------------------------------
@admin.register(ProjectStage)
class ProjectStageAdmin(admin.ModelAdmin):
    list_display = ('project', 'stage', 'is_completed', 'date_completed')
    search_fields = ('project', 'stage', 'is_completed', 'date_completed')
    list_filter = ('project', 'stage', 'is_completed', 'date_completed')

# --------------------------------------------------
# PROJECT DOR ADMIN
# --------------------------------------------------
@admin.register(ProjectDOR)
class ProjectDORAdmin(admin.ModelAdmin):
    list_display = ('project', 'date')
    search_fields = ('project', 'date')
    list_filter = ('project', 'date')

# --------------------------------------------------
# FOLLOWUP ADMIN
# --------------------------------------------------
@admin.register(Followup)
class FollowupAdmin(admin.ModelAdmin):
    list_display = ('lead', 'project', 'followup_date', 'status', 'response')
    search_fields = ('lead', 'project', 'followup_date', 'status', 'response')
    list_filter = ('lead', 'project', 'followup_date', 'status',)

# --------------------------------------------------
# APPOINTMENT ADMIN
# --------------------------------------------------
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('lead', 'project', 'date', 'status', 'response')
    search_fields = ('lead', 'project', 'date', 'status', 'response')
    list_filter = ('lead', 'project', 'date', 'status',)

# --------------------------------------------------
# WARRANTY ADMIN
# --------------------------------------------------
@admin.register(Warranty)
class WarrantyAdmin(admin.ModelAdmin):
    list_display = ('project', 'type', 'from_date', 'to_date', 'item_name', 'serial_number')
    search_fields = ('project', 'type', 'from_date', 'to_date', 'item_name', 'serial_number')
    list_filter = ('project', 'type', 'from_date', 'to_date')

# --------------------------------------------------
# AMC ADMIN
# --------------------------------------------------
@admin.register(AMC)
class AMCAdmin(admin.ModelAdmin):
    list_display = ('project', 'from_date', 'to_date', 'duration', 'intervel_months')
    search_fields = ('project', 'from_date', 'to_date', )
    list_filter = ('project', 'from_date', 'to_date', )

# --------------------------------------------------
# AMC VISIT ADMIN
# --------------------------------------------------
@admin.register(AMCVisit)
class AMCVisitAdmin(admin.ModelAdmin):
    list_display = ('project', 'visit_date', 'is_completed', 'completed_at')
    search_fields = ('project', 'visit_date', 'is_completed', 'completed_at')
    list_filter = ('project', 'visit_date', 'is_completed', 'completed_at')

# --------------------------------------------------
# SERVICE CALL ADMIN
# --------------------------------------------------
@admin.register(ServiceCall)
class ServiceCallAdmin(admin.ModelAdmin):
    list_display = ('project', 'customer', 'status', 'complaint_date', 'is_rectified')
    search_fields = ('project', 'customer', 'status', 'complaint_date', 'is_rectified')
    list_filter = ('project', 'customer', 'status', 'complaint_date', 'is_rectified')