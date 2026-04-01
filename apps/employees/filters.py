from django_filters import rest_framework as filters
from django.db import models
from apps.employees.models import Employee


class EmployeeFilter(filters.FilterSet):
    role = filters.CharFilter(lookup_expr='exact')
    is_active = filters.BooleanFilter()
    first_name = filters.CharFilter(field_name='user__first_name', lookup_expr='icontains')
    last_name = filters.CharFilter(field_name='user__last_name', lookup_expr='icontains')
    job_title = filters.CharFilter(lookup_expr='icontains')
    date_joined_after = filters.DateFilter(field_name='user__date_joined', lookup_expr='gte')
    date_joined_before = filters.DateFilter(field_name='user__date_joined', lookup_expr='lte')
    full_name = filters.CharFilter(method='filter_full_name')
    search = filters.CharFilter(method='filter_search')

    class Meta:
        model = Employee
        fields = ['role', 'is_active', 'job_title', 'first_name', 'last_name']

    def filter_full_name(self, queryset, name, value):
        return queryset.filter(
            models.Q(user__first_name__icontains=value) |
            models.Q(user__last_name__icontains=value)
        )

    def filter_search(self, queryset, name, value):
        return queryset.filter(
            models.Q(user__first_name__icontains=value) |
            models.Q(user__last_name__icontains=value) |
            models.Q(job_title__icontains=value) |
            models.Q(role__icontains=value)
        )
