from django.urls import path
from api.workforce import views

app_name = 'api_workforce'

urlpatterns = [
    path('departments/list/', views.DepartmentListView.as_view(), name='departments-list'),
    path('department/details/<slug:slug>/', views.DepartmentDetailView.as_view(), name='department-details'),

    path('designations/list/', views.DesignationListView.as_view(), name='designations-list'),
    path('designation/details/<slug:slug>/', views.DesignationDetailView.as_view(), name='designation-details'),

    path('employees/list/', views.EmployeeListView.as_view(), name='employee-list'),
    path('employee/details/<slug:slug>/', views.EmployeeDetailView.as_view(), name='employee-details'),
]