from rest_framework import serializers

from workforce.models import Department, Designation, Employee, Salary
from users.models import User

from api.auth.serializers import UserSerializer

from core.mixins import RepMixin

# --------------------------------------------------
# DEPARTMENT SERIALIZER
# --------------------------------------------------
class DepartmentSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = Department
        fields = [
            'id', 'slug', 'title', 'status', 'description'
        ]

# --------------------------------------------------
# DEPARTMENT MINIMAL SERIALIZER
# --------------------------------------------------
class DepartmentMinimalSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = Department
        fields = [
            'id', 'slug', 'title'
        ]

# --------------------------------------------------
# DESIGNATION SERIALIZER
# --------------------------------------------------
class DesignationSerializer(RepMixin, serializers.ModelSerializer):
    department = DepartmentMinimalSerializer(read_only=True)
    department_id = serializers.PrimaryKeyRelatedField(
        source = 'department',
        queryset = Department.active_objects.all(),
        write_only = True,
    )

    class Meta:
        model = Designation
        fields = [
            'id', 'slug', 'title', 'status', 
            'department', 'department_id', 'description'
        ]

# --------------------------------------------------
# DESIGNATION MINIMAL SERIALIZER
# --------------------------------------------------
class DesignationMinimalSerializer(RepMixin, serializers.ModelSerializer):

    class Meta:
        model = Designation
        fields = [
            'id', 'slug', 'title'
        ]

# --------------------------------------------------
# EMPLOYEE SERIALIZER
# --------------------------------------------------
class EmployeeSerializer(RepMixin, serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    user_id = serializers.PrimaryKeyRelatedField(
        source = 'user',
        queryset = User.objects.all(),
        write_only = True,
    )

    department = DepartmentMinimalSerializer(read_only=True)
    department_id = serializers.PrimaryKeyRelatedField(
        source = 'department',
        queryset = Department.active_objects.all(),
        write_only = True,
    )

    designation = DesignationMinimalSerializer(read_only=True)
    designation_id = serializers.PrimaryKeyRelatedField(
        source = 'designation',
        queryset = Designation.active_objects.all(),
        write_only = True,
    )

    class Meta:
        model = Employee
        fields = [
            'id', 'slug', 'user', 'user_id', 'status', 'department', 'department_id', 
            'designation', 'designation_id', 'salary_type', 'starting_salary'
        ]

# --------------------------------------------------
# EMPLOYEE MINIMAL SERIALIZER
# --------------------------------------------------
class EmployeeMinimalSerializer(RepMixin, serializers.ModelSerializer):

    first_name = serializers.CharField(
        source = 'user.first_name',
        read_only = True
    )

    last_name = serializers.CharField(
        source = 'user.last_name',
        read_only = True
    )

    department = serializers.CharField(
        source = 'department.title',
        read_only = True
    )

    designation = serializers.CharField(
        source = 'designation.title',
        read_only = True
    )

    class Meta:
        model = Employee
        fields = [
            'id', 'slug', 'first_name', 'last_name', 
            'department', 'designation'
        ]

# --------------------------------------------------
# SALARY SERIALIZER
# --------------------------------------------------
class SalarySerializer(RepMixin, serializers.ModelSerializer):
    employee = EmployeeMinimalSerializer(read_only=True)
    designation_id = serializers.PrimaryKeyRelatedField(
        source = 'employee',
        queryset = Employee.active_objects.all(),
        write_only = True,
    )

    class Meta:
        model = Salary
        fields = [
            'id', 'slug', 'employee', 'employee_id',
            'effective_from', 'amount'
        ]