from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from apps.billing.models import PricingConfig, Invoice, Payment
from apps.billing.serializers import (
    PricingConfigSerializer,
    InvoiceSerializer,
    PaymentSerializer
)

class PricingConfigViewSet(viewsets.ModelViewSet):
    queryset = PricingConfig.objects.all().select_related('region', 'district')
    serializer_class = PricingConfigSerializer
    permission_classes = [permissions.IsAdminUser]
    filter_backends = [filters.SearchFilter]
    search_fields = ['region__name', 'district__name']

class InvoiceViewSet(viewsets.ModelViewSet):
    serializer_class = InvoiceSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['status', 'month', 'kindergarten']
    ordering_fields = ['month', 'amount']
    ordering = ['-month']

    def get_queryset(self):

        user = self.request.user

        if user.is_superuser:
            return Invoice.objects.all().select_related('child', 'kindergarten')

        if user.user_type == 'kindergarten_admin' and user.kindergarten:
            return Invoice.objects.filter(kindergarten=user.kindergarten).select_related('child', 'kindergarten')

        if user.user_type == 'parent':
            return Invoice.objects.filter(child__parent=user).select_related('child', 'kindergarten')

        return Invoice.objects.none()

class PaymentViewSet(viewsets.ModelViewSet):
    serializer_class = PaymentSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['method', 'invoice']

    def get_queryset(self):
        user = self.request.user

        if user.is_superuser:
            return Payment.objects.all().select_related('invoice')

        if user.user_type == 'kindergarten_admin' and user.kindergarten:
            return Payment.objects.filter(invoice__kindergarten=user.kindergarten).select_related('invoice')

        if user.user_type == 'parent':
            return Payment.objects.filter(invoice__child__parent=user).select_related('invoice')

        return Payment.objects.none()