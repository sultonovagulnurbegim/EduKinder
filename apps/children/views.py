from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from apps.children.models import Child
from apps.children.serializers import (
    ChildSerializer,
    ChildListSerializer,
    ChildDetailSerializer
)

class ChildViewSet(viewsets.ModelViewSet):
    queryset = Child.objects.all()
    serializer_class = ChildSerializer

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter
    ]

    search_fields = [
        'first_name',
        'last_name',
        'group_id',
        'age',
        'user__phone',
        'user__email'
    ]

    filterset_fields = {
        'age': ['exact', 'gte', 'lte'],
        'group_id': ['exact'],
        'is_active': ['exact'],
        'created_at': ['gte', 'lte'],
    }

    ordering_fields = [
        'first_name',
        'last_name',
        'group_id',
        'age',
        'created_at',
        'updated_at'
    ]
    ordering = ['-created_at']

    def get_serializer_class(self):
        if self.action == 'list':
            return ChildListSerializer
        elif self.action == 'retrieve':
            return ChildDetailSerializer
        return ChildSerializer

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            permission_classes = [IsAuthenticated, IsAdminUser]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):

        serializer.save(
            user=self.request.user
        )

    def perform_update(self, serializer):
        serializer.save()

    def get_queryset(self):
        queryset = super().get_queryset()
        user = self.request.user
        if user.is_authenticated and hasattr(user, 'employee_profile'):
            employee = user.employee_profile
            if employee.role == 'teacher':
                queryset = queryset.filter(teacher=employee)
            elif employee.role == 'parent':
                queryset = queryset.filter(parent=employee)
        return queryset