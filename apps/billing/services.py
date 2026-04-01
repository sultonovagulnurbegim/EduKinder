from decimal import Decimal
from django.db import models
from apps.billing.models import PricingConfig, Invoice, Payment


class BillingService:
    DEFAULT_PRICE = Decimal('200000.00')

    @staticmethod
    def get_child_price(kindergarten):
        if not kindergarten:
            return BillingService.DEFAULT_PRICE

        if kindergarten.custom_price:
            return kindergarten.custom_price

        pricing = PricingConfig.objects.filter(
            region=kindergarten.region,
            district=kindergarten.district,
            is_active=True
        ).first()

        if pricing:
            return pricing.base_price

        return BillingService.DEFAULT_PRICE

    @staticmethod
    def create_monthly_invoices(year, month):

        from apps.children.models import Child

        invoices_created = []
        children_list = Child.objects.filter(is_active=True)

        for child in children_list:
            existing = Invoice.objects.filter(
                child=child,
                month__year=year,
                month__month=month
            ).exists()

            if not existing:
                amount = BillingService.get_child_price(child.kindergarten)

                invoice = Invoice.objects.create(
                    child=child,
                    kindergarten=child.kindergarten,
                    amount=amount,
                    month=f"{year}-{month:02d}-01",
                    due_date=f"{year}-{month:02d}-15",
                    discount=0
                )
                invoices_created.append(invoice)

        return invoices_created

    @staticmethod
    def get_child_debt(child):

        invoices = Invoice.objects.filter(
            child=child,
            status__in=['pending', 'overdue']
        )

        total_debt = Decimal('0.00')
        for invoice in invoices:
            final_amount = invoice.get_final_amount()
            paid_amount = invoice.payments.aggregate(
                total=models.Sum('amount')
            )['total'] or Decimal('0.00')
            total_debt += final_amount - paid_amount

        return total_debt

    @staticmethod
    def get_kindergarten_monthly_income(kindergarten, year, month):

        invoices = Invoice.objects.filter(
            kindergarten=kindergarten,
            month__year=year,
            month__month=month,
            status='paid'
        )
        total_income = Decimal('0.00')
        for invoice in invoices:
            total_income += invoice.get_final_amount()
        return total_income
