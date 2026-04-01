from rest_framework import serializers
from .models import PricingConfig, Invoice, Payment

class PricingConfigSerializer(serializers.ModelSerializer):
    region_name = serializers.CharField(source='region.name', read_only=True)
    district_name = serializers.CharField(source='district.name', read_only=True)
    location = serializers.SerializerMethodField()

    class Meta:
        model = PricingConfig
        fields = [
            'id', 'region', 'district', 'region_name', 'district_name',
            'base_price', 'is_active', 'location'
        ]

    def get_location(self, obj):
        if obj.district:
            return f"{obj.district.name}, {obj.district.region.name if obj.district.region else ''}"
        elif obj.region:
            return obj.region.name
        return "Umumiy"

class InvoiceSerializer(serializers.ModelSerializer):
    child_name = serializers.CharField(source='child.get_full_name', read_only=True)
    kindergarten_name = serializers.CharField(source='kindergarten.name', read_only=True)
    final_amount = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        read_only=True,
        source='get_final_amount'
    )
    status_display = serializers.CharField(source='get_status_display', read_only=True)

    class Meta:
        model = Invoice
        fields = [
            'id', 'child', 'child_name', 'kindergarten', 'kindergarten_name',
            'amount', 'final_amount', 'month', 'due_date', 'status',
            'status_display', 'paid_date', 'discount', 'created_at'
        ]
        read_only_fields = ['created_at']


class PaymentSerializer(serializers.ModelSerializer):
    invoice_amount = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        read_only=True,
        source='invoice.amount'
    )
    method_display = serializers.CharField(source='get_method_display', read_only=True)

    class Meta:
        model = Payment
        fields = [
            'id', 'invoice', 'invoice_amount', 'amount', 'payment_date',
            'method', 'method_display', 'transaction_id', 'notes'
        ]
        read_only_fields = ['payment_date']


class InvoiceDetailSerializer(InvoiceSerializer):
    """Invoice batafsil ma'lumot uchun"""
    payments = PaymentSerializer(many=True, read_only=True)
    remaining_amount = serializers.SerializerMethodField()

    class Meta(InvoiceSerializer.Meta):
        fields = InvoiceSerializer.Meta.fields + ['payments', 'remaining_amount']

    def get_remaining_amount(self, obj):
        paid_amount = obj.payments.aggregate(
            total=models.Sum('amount')
        )['total'] or 0
        final_amount = obj.get_final_amount()
        return final_amount - paid_amount