from rest_framework.exceptions import PermissionDenied
from apps.employees.models import Employee

def check_manager_permissions(manager_user, target_role, action="create"):

    MANAGER_ALLOWED_ROLES = ['employee', 'teacher', 'cook', 'nurse',
                             'director', 'cleaner', 'parent', 'both']

    if action == "create" and target_role not in MANAGER_ALLOWED_ROLES:
        raise PermissionDenied(
            f"Manager can only create these roles: {MANAGER_ALLOWED_ROLES}"
        )
    return True

def check_employee_permissions(employee_user, target_instance):
    if employee_user != target_instance.user:
        raise PermissionDenied("You can only see your own data.")
    return True

def validate_role_value(value):
    valid_roles = [choice[0] for choice in Employee.ROLE_CHOICES]

    if value not in valid_roles:
        raise ValueError(f"Role '{value}' not available. Select: {valid_roles}")
    return value