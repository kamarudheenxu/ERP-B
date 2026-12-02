from rest_framework import generics, status
from rest_framework.filters import OrderingFilter

from django_filters.rest_framework import DjangoFilterBackend

from workforce.models import Department, Designation, Employee, Salary

from core.utils import api_response
from core.functions import paginate_instances

from api.workforce.serializers import DepartmentSerializer, DesignationSerializer, EmployeeSerializer, SalarySerializer
from api.workforce.filters import DepartmentFilter, DesignationFilter, EmployeeFilter, SalaryFilter

# --------------------------------------------------
# DEPARTMENT LIST & CREATE VIEW
# --------------------------------------------------
class DepartmentListView(generics.ListCreateAPIView):
    queryset = Department.active_objects.all()
    serializer_class = DepartmentSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = DepartmentFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        departments = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Department retrieved successfully",
            data={
                "departments": departments,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Department created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Department creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# DEPARTMENT RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class DepartmentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Department.active_objects.all()
    serializer_class = DepartmentSerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Department retrieved successfully",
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
                message="Department updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Department update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Department deleted successfully",
            status=status.HTTP_200_OK
        )

# --------------------------------------------------
# DESIGNATION LIST & CREATE VIEW
# --------------------------------------------------
class DesignationListView(generics.ListCreateAPIView):
    queryset = Designation.active_objects.all()
    serializer_class = DesignationSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = DesignationFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        designations = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Designations retrieved successfully",
            data={
                "designations": designations,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Designation created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Designation creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# DESIGNATION RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class DesignationDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Designation.active_objects.all()
    serializer_class = DesignationSerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Designation retrieved successfully",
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
                message="Designation updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Designation update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Designation deleted successfully",
            status=status.HTTP_200_OK
        )

# --------------------------------------------------
# EMPLOYEE LIST & CREATE VIEW
# --------------------------------------------------
class EmployeeListView(generics.ListCreateAPIView):
    queryset = Employee.active_objects.all()
    serializer_class = EmployeeSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = EmployeeFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        employees = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Employees retrieved successfully",
            data={
                "employees": employees,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Employee created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Employee creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# EMPLOYEE RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class EmployeeDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Employee.active_objects.all()
    serializer_class = EmployeeSerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Employee retrieved successfully",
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
                message="Employee updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Employee update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Employee deleted successfully",
            status=status.HTTP_200_OK
        )

# --------------------------------------------------
# SALARY LIST & CREATE VIEW
# --------------------------------------------------
class SalaryListView(generics.ListCreateAPIView):
    queryset = Salary.active_objects.all()
    serializer_class = SalarySerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = SalaryFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        salaries = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Salaries retrieved successfully",
            data={
                "salaries": salaries,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Salary created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Salary creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# SALARY RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class SalaryDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Salary.active_objects.all()
    serializer_class = SalarySerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Salary retrieved successfully",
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
                message="Salary updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Salary update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Salary deleted successfully",
            status=status.HTTP_200_OK
        )