from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Attendance
from .serializers import AttendanceSerializer

class AttendanceViewSet(viewsets.ModelViewSet):
    serializer_class = AttendanceSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['child', 'group', 'status', 'date']
    ordering_fields = ['date', 'check_in_time']
    ordering = ['-date']

    def get_queryset(self):
        user = self.request.user

        if user.is_superuser:
            return Attendance.objects.all().select_related('child', 'group')

        if user.user_type == 'kindergarten_admin' and user.kindergarten:
            return Attendance.objects.filter(
                group__kindergarten=user.kindergarten
            ).select_related('child', 'group')

        if user.user_type == 'parent':
            return Attendance.objects.filter(
                child__parent=user
            ).select_related('child', 'group')

        if user.user_type == 'employee' and hasattr(user, 'employee'):
            return Attendance.objects.filter(
                group__teacher=user.employee
            ).select_related('child', 'group')

        return Attendance.objects.none()