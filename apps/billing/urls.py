# apps/billing/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.billing.views import (
    PricingConfigViewSet,
    InvoiceViewSet,
    PaymentViewSet
)

router = DefaultRouter()

# Har bir ViewSet ni alohida register qilish
router.register(r'pricing', PricingConfigViewSet, basename='pricing')
router.register(r'invoices', InvoiceViewSet, basename='invoice')
router.register(r'payments', PaymentViewSet, basename='payment')

urlpatterns = [
    path('', include(router.urls)),
]