from rest_framework import permissions
from apps.employees.models import Employee


class IsManager(permissions.BasePermission):
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        if request.user.is_superuser:
            return True

        try:
            return request.user.employee_profile.role == 'manager'
        except Employee.DoesNotExist:
            return False


class IsManagerOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):

        if request.method in permissions.SAFE_METHODS:
            return True

        if not request.user.is_authenticated:
            return False

        if request.user.is_superuser:
            return True

        try:
            return request.user.employee_profile.role == 'manager'
        except Employee.DoesNotExist:
            return False

class IsOwnerOrManager(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True

        try:
            if request.user.employee_profile.role == 'manager':
                return True
        except Employee.DoesNotExist:
            pass
        return obj.user == request.user