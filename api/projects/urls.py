from django.urls import path
from api.projects import views

app_name = 'api_projects'

urlpatterns = [
    path('list/', views.ProjectListView.as_view(), name='projects-list'),
    path('details/<slug:slug>/', views.ProjectDetailView.as_view(), name='project-details'),

    path('dors/list/', views.ProjectDORListView.as_view(), name='projects-dor-list'),
    path('dor/details/<slug:slug>/', views.ProjectDORDetailView.as_view(), name='project-dor-details'),

    path('followups/list/', views.FollowupListView.as_view(), name='followups-list'),
    path('followup/details/<slug:slug>/', views.FollowupDetailView.as_view(), name='followup-details'),

    path('appointments/list/', views.AppointmentListView.as_view(), name='appointments-list'),
    path('appointment/details/<slug:slug>/', views.AppointmentDetailView.as_view(), name='appointment-details'),

    path('amc/list/', views.AMCListView.as_view(), name='amc-list'),
    path('amc/details/<slug:slug>/', views.AMCDetailView.as_view(), name='amc-details'),

    path('service-calls/list/', views.ServiceCallListView.as_view(), name='service-call-list'),
    path('service-call/details/<slug:slug>/', views.ServiceCallDetailView.as_view(), name='service-call-details'),
]