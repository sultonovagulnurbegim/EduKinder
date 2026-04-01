from django.db import models

class PricingConfig(models.Model):
    region = models.ForeignKey(
        'kindergartens.Region',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Region"
    )
    district = models.ForeignKey(
        'kindergartens.District',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="District"
    )
    base_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Basic monthly payment"
    )
    is_active = models.BooleanField(default=True, verbose_name="Active")

    class Meta:
        verbose_name = "Price setting"

    def __str__(self):
        location = self.district or self.region or "General"
        return f"{location}: {self.base_price} usd"


class Invoice(models.Model):
    STATUS_CHOICES = [
        ('pending', "Pending"),
        ('paid', "Paid"),
        ('overdue', "Overdue"),
        ('cancelled', "Cancelled"),
    ]

    child = models.ForeignKey(
        'children.Child',
        on_delete=models.CASCADE,
        related_name='invoices',
    )
    kindergarten = models.ForeignKey(
        'kindergartens.Kindergarten',
        on_delete=models.CASCADE,
        related_name='invoices',
    )
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )
    month = models.DateField(verbose_name="Payment month")
    due_date = models.DateField(verbose_name="Payment term")
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )
    paid_date = models.DateField(null=True, blank=True, verbose_name="Date paid")
    discount = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0,
        verbose_name="Discount (%)"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Payment document"
        ordering = ['-month']

    def __str__(self):
        return f"{self.child} - {self.month} - {self.amount} usd"

    def get_final_amount(self):
        if self.discount > 0:
            return self.amount * (1 - self.discount / 100)
        return self.amount

class Payment(models.Model):
    PAYMENT_METHODS = [
        ('cash', "Cash"),
        ('card', "Card"),
        ('transfer', "Transfer"),
    ]

    invoice = models.ForeignKey(
        Invoice,
        on_delete=models.CASCADE,
        related_name='payments'
    )
    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name="Amount paid"
    )
    payment_date = models.DateField(auto_now_add=True, verbose_name="Payment date")
    method = models.CharField(
        max_length=20,
        choices=PAYMENT_METHODS
    )
    transaction_id = models.CharField(
        max_length=100,
        blank=True
    )
    notes = models.TextField(blank=True, verbose_name="Comment")

    class Meta:
        verbose_name = "Payment"

    def __str__(self):
        return f"{self.invoice} - {self.amount} usd"