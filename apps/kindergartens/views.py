from rest_framework import viewsets, permissions
from apps.kindergartens.models import Kindergarten
from apps.kindergartens.serializers import KindergartenSerializer

class IsAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user and request.user.is_staff

class KindergartensViewSet(viewsets.ModelViewSet):
    queryset = Kindergarten.objects.all().select_related('region', 'district')
    serializer_class = KindergartenSerializer
    permission_classes = [IsAdminOrReadOnly]

    def get_queryset(self):
        return Kindergarten.objects.filter(status='active')

    def perform_destroy(self, instance):
        instance.status = 'inactive'
        instance.save()
