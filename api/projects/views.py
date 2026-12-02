from rest_framework import generics, status
from rest_framework.filters import OrderingFilter

from django_filters.rest_framework import DjangoFilterBackend

from projects.models import Project, ProjectDOR, Followup, Appointment, Warranty, AMC, AMCVisit, ServiceCall

from core.utils import api_response
from core.functions import paginate_instances

from api.projects.serializers import (
    ProjectSerializer, ProjectDORSerializer, FollowupSerializer, AppointmentSerializer, WarrantySerializer,
    AMCSerializer, AMCVisitSerializer, ServiceCallSerializer
)
from api.projects.filters import (
    ProjectFilter, ProjectDORFilter, FollowupFilter, AppointmentFilter, WarrantyFilter,
    AMCFilter, AMCVisitFilter, ServiceCallFilter
)

# --------------------------------------------------
# PROJECT LIST & CREATE VIEW
# --------------------------------------------------
class ProjectListView(generics.ListCreateAPIView):
    queryset = Project.active_objects.all()
    serializer_class = ProjectSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = ProjectFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        projects = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Projects retrieved successfully",
            data={
                "projects": projects,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Project created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Project creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# PROJECT RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class ProjectDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Project.active_objects.all()
    serializer_class = ProjectSerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Project retrieved successfully",
            data=serializer.data,
            status=status.HTTP_200_OK
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Project updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Project update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Project deleted successfully",
            status=status.HTTP_200_OK
        )

# --------------------------------------------------
# PROJECT DOR LIST & CREATE VIEW
# --------------------------------------------------
class ProjectDORListView(generics.ListCreateAPIView):
    queryset = ProjectDOR.active_objects.all()
    serializer_class = ProjectDORSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = ProjectDORFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        project_dors = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Project DOR's retrieved successfully",
            data={
                "project_dors": project_dors,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Project DOR created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Project DOR creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# PROJECT DOR RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class ProjectDORDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ProjectDOR.active_objects.all()
    serializer_class = ProjectDORSerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Project DOR retrieved successfully",
            data=serializer.data,
            status=status.HTTP_200_OK
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Project DOR updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Project DOR update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Project DOR deleted successfully",
            status=status.HTTP_200_OK
        )

# --------------------------------------------------
# FOLLOWUP LIST & CREATE VIEW
# --------------------------------------------------
class FollowupListView(generics.ListCreateAPIView):
    queryset = Followup.active_objects.all()
    serializer_class = FollowupSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = FollowupFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        followups = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Followups retrieved successfully",
            data={
                "followups": followups,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Followup created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Followup creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# FOLLOWUP RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class FollowupDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Followup.active_objects.all()
    serializer_class = FollowupSerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Followup retrieved successfully",
            data=serializer.data,
            status=status.HTTP_200_OK
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Followup updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Followup update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Followup deleted successfully",
            status=status.HTTP_200_OK
        )

# --------------------------------------------------
# APPOINTMENT LIST & CREATE VIEW
# --------------------------------------------------
class AppointmentListView(generics.ListCreateAPIView):
    queryset = Appointment.active_objects.all()
    serializer_class = AppointmentSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = AppointmentFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        appointments = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Appointments retrieved successfully",
            data={
                "appointments": appointments,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Appointment created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Appointment creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# APPOINTMENT RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class AppointmentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Appointment.active_objects.all()
    serializer_class = AppointmentSerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Appointment retrieved successfully",
            data=serializer.data,
            status=status.HTTP_200_OK
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Appointment updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Appointment update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Appointment deleted successfully",
            status=status.HTTP_200_OK
        )

# --------------------------------------------------
# AMC LIST & CREATE VIEW
# --------------------------------------------------
class AMCListView(generics.ListCreateAPIView):
    queryset = AMC.active_objects.all()
    serializer_class = AMCSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = AMCFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        amcs = self.get_serializer(paginated, many=True).data

        return api_response(
            message="AMCs retrieved successfully",
            data={
                "amcs": amcs,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="AMC created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="AMC creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# AMC RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class AMCDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = AMC.active_objects.all()
    serializer_class = AMCSerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="AMC retrieved successfully",
            data=serializer.data,
            status=status.HTTP_200_OK
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="AMC updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="AMC update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="AMC deleted successfully",
            status=status.HTTP_200_OK
        )

# --------------------------------------------------
# WARRANTY LIST & CREATE VIEW
# --------------------------------------------------
class WarrantyListView(generics.ListCreateAPIView):
    queryset = Warranty.active_objects.all()
    serializer_class = WarrantySerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = WarrantyFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        warranty = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Warranty retrieved successfully",
            data={
                "warranty": warranty,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Warranty created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Warranty creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# WARRANTY RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class WarrantyDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Warranty.active_objects.all()
    serializer_class = WarrantySerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Warranty retrieved successfully",
            data=serializer.data,
            status=status.HTTP_200_OK
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Warranty updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Warranty update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Warranty deleted successfully",
            status=status.HTTP_200_OK
        )

# --------------------------------------------------
# SERVICE CALL LIST & CREATE VIEW
# --------------------------------------------------
class ServiceCallListView(generics.ListCreateAPIView):
    queryset = ServiceCall.active_objects.all()
    serializer_class = ServiceCallSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = ServiceCallFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        service_calls = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Service calls retrieved successfully",
            data={
                "service_calls": service_calls,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Service call created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Service call creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# SERVICE CALL RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class ServiceCallDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = ServiceCall.active_objects.all()
    serializer_class = ServiceCallSerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Service call retrieved successfully",
            data=serializer.data,
            status=status.HTTP_200_OK
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Service call updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Service call update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Service call deleted successfully",
            status=status.HTTP_200_OK
        )