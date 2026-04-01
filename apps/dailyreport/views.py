from rest_framework import viewsets, permissions, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import GroupDailyReport
from .serializers import GroupDailyReportSerializer


class GroupDailyReportViewSet(viewsets.ModelViewSet):
    serializer_class = GroupDailyReportSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['group', 'date', 'is_approved']
    ordering_fields = ['date', 'created_at']
    ordering = ['-date']

    def get_queryset(self):
        user = self.request.user
        if user.is_superuser:
            return GroupDailyReport.objects.all().select_related('group', 'teacher')

        if user.user_type == 'employee' and hasattr(user, 'employee'):
            if user.employee.role in ['teacher', 'both']:
                return GroupDailyReport.objects.filter(
                    teacher=user.employee
                ).select_related('group', 'teacher')

        if user.user_type == 'parent' and hasattr(user, 'employee'):
            child = user.employee.parent_children.first()
            if child and child.group:
                return GroupDailyReport.objects.filter(
                    group=child.group,
                    is_approved=True
                ).select_related('group', 'teacher')
        return GroupDailyReport.objects.none()

    @action(detail=True, methods=['get'])
    def child_note(self, request, pk=None):
        report = self.get_object()
        child_id = request.query_params.get('child_id')

        if child_id:
            note = report.get_individual_note(child_id)
            return Response({
                'report_id': report.id,
                'child_id': child_id,
                'note': note
            })
        return Response({'error': 'child_id parameter is required'}, status=400)

    @action(detail=True, methods=['post'])
    def add_note(self, request, pk=None):
        report = self.get_object()
        child_id = request.data.get('child_id')
        note = request.data.get('note')

        if not child_id or not note:
            return Response(
                {'error': 'child_id and note are required'},
                status=400
            )
        report.add_individual_note(child_id, note)
        return Response({'status': 'Note added'})

    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        report = self.get_object()
        report.is_approved = True
        report.save()
        return Response({'status': 'Report approved'})