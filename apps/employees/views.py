from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.utils import timezone
from apps.employees.models import Employee
from apps.employees.serializers.employee_serializers import EmployeeSerializer
from apps.employees.permissions import IsManagerOrReadOnly, IsOwnerOrManager
from apps.employees.filters import EmployeeFilter


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = [IsManagerOrReadOnly]

    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter
    ]

    filterset_class = EmployeeFilter

    search_fields = [
        'user__first_name',
        'user__last_name',
        'user__phone',
        'job_title'
    ]

    ordering_fields = [
        'user__date_joined',
        'user__first_name',
        'user__last_name',
        'role'
    ]
    ordering = ['-user__date_joined']

    def get_permissions(self):

        if self.action == 'retrieve':
            self.permission_classes = [IsOwnerOrManager]
        elif self.action in ['update', 'partial_update', 'destroy']:
            self.permission_classes = [IsManagerOrReadOnly]
        return super().get_permissions()

    def perform_create(self, serializer):
        serializer.save(
            created_by=self.request.user,
            created_at=timezone.now()
        )