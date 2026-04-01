from django_filters import rest_framework as filters
from .models import Kindergarten


class KindergartenFilter(filters.FilterSet):
    name = filters.CharFilter(lookup_expr='icontains')
    region_name = filters.CharFilter(field_name='region__name', lookup_expr='icontains')
    district_name = filters.CharFilter(field_name='district__name', lookup_expr='icontains')
    min_capacity = filters.NumberFilter(field_name='capacity', lookup_expr='gte')
    max_capacity = filters.NumberFilter(field_name='capacity', lookup_expr='lte')

    class Meta:
        model = Kindergarten
        fields = ['name', 'region', 'district', 'status', 'capacity']