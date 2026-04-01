from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from apps.groups.models import Group
from apps.groups.serializers import GroupSerializer


class GroupViewSet(viewsets.ModelViewSet):
    queryset = Group.objects.all()
    serializer_class = GroupSerializer

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter
    ]

    filterset_fields = {
        'age_group': ['exact'],
        'is_active': ['exact'],
        'teacher': ['exact'],
        'assistant': ['exact'],
        'capacity': ['exact', 'gte', 'lte'],
        'room_number': ['exact']
    }

    search_fields = ['name', 'notes', 'age_group']
    ordering_fields = ['name', 'created_at', 'capacity', 'age_group']
    ordering = ['name']