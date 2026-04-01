from drf_spectacular.utils import extend_schema_field
from rest_framework import serializers
from apps.employees.models import Employee
from .validators import check_manager_permissions


class EmployeeSerializer(serializers.ModelSerializer):
    first_name = serializers.CharField(source='user.first_name', read_only=True)
    last_name = serializers.CharField(source='user.last_name', read_only=True)
    full_name = serializers.SerializerMethodField(read_only=True)
    phone = serializers.CharField(source='user.phone', read_only=True)
    kindergarten_name = serializers.CharField(source='kindergarten.name', read_only=True)
    class Meta:
        model = Employee
        fields = ['id', 'first_name', 'last_name', 'full_name', 'role', 'phone', 'job_title',
                  'kindergarten', 'kindergarten_name', 'created_at', 'is_active', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at', 'full_name',
                           'first_name', 'last_name', 'phone']

    @extend_schema_field(serializers.CharField())
    def get_full_name(self, obj):
        if obj.user:
            return f"{obj.user.first_name} {obj.user.last_name}".strip()
        return ""

    def validate_role(self, value):
        request = self.context.get('request')

        valid_roles = [choice[0] for choice in Employee.ROLE_CHOICES]
        if value not in valid_roles:
            raise serializers.ValidationError(
                f"Role '{value}' not available. Select: {valid_roles}"
            )

        if not request:
            return value

        if not request.user or request.user.is_anonymous:
            raise serializers.ValidationError(
                "Unauthenticated user"
            )

        if request.user.is_superuser:
            return value

        try:
            current_employee = request.user.employee_profile
        except Employee.DoesNotExist:
            raise serializers.ValidationError("You do not have a profile.")

        if not self.instance:
            if current_employee.role == 'manager':
                check_manager_permissions(request.user, value, "create")
            else:
                raise serializers.ValidationError(
                    "You do not have permission to create a new employee."
                )

        else:
            if current_employee.role == 'manager':
                if self.instance.user == request.user:
                    raise serializers.ValidationError(
                        "Manager cannot change their information here."
                    )
                check_manager_permissions(request.user, value, "update")
            elif self.instance.user != request.user:
                raise serializers.ValidationError(
                    "You can only edit your own information."
                )
        return value

    def create(self, validated_data):
        return Employee.objects.create(**validated_data)

    def update(self, instance, validated_data):
        return super().update(instance, validated_data)