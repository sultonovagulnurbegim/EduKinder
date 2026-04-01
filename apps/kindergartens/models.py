from django.db import models

class Region(models.Model):
    name = models.CharField(max_length=30, verbose_name="Region name")

    class Meta:
        verbose_name = "Region"

    def __str__(self):
        return self.name

class District(models.Model):
    name = models.CharField(max_length=100, verbose_name="Tuman nomi")
    region = models.ForeignKey(
        Region,
        on_delete=models.CASCADE,
        related_name='districts'
    )

    class Meta:
        verbose_name = "District"

    def __str__(self):
        return f"{self.name}, {self.region.name}"

class Kindergarten(models.Model):
    STATUS_CHOICES = [
        ('active', "Active"),
        ('inactive', "Inactive"),
    ]

    name = models.CharField(max_length=30, verbose_name="Kindergarten name")
    license_number = models.CharField(
        max_length=50,
        blank=True,
        verbose_name="License number"
    )
    region = models.ForeignKey(
        Region,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='kindergartens'
    )
    district = models.ForeignKey(
        District,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='kindergartens'
    )
    address = models.TextField(verbose_name="Full address")
    phone = models.CharField(max_length=20, verbose_name="Phone number")
    work_start_time = models.TimeField(
        default='08:00',
        verbose_name="Start time"
    )
    work_end_time = models.TimeField(
        default='17:00',
        verbose_name="End time"
    )
    capacity = models.PositiveIntegerField(
        default=100,
        verbose_name="Maximum capacity (number of children)"
    )
    custom_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        verbose_name="Special monthly payment"
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='active',
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Kindergarten"
        verbose_name_plural = "Kindergartens"
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_location(self):
        if self.district:
            return f"{self.district.name}, {self.region.name if self.region else ''}"
        elif self.region:
            return self.region.name
        return "Unidentified"

    def get_monthly_fee(self):
        if self.custom_price:
            return self.custom_price

        from apps.billing.models import PricingConfig
        pricing = PricingConfig.objects.filter(
            region=self.region,
            district=self.district,
            is_active=True
        ).first()
        return pricing.base_price if pricing else None

    def is_full(self):
        from apps.children.models import Child
        current_count = Child.objects.filter(
            kindergarten=self,
            is_active=True
        ).count()
        return current_count >= self.capacity