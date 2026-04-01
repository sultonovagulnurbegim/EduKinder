from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import GroupDailyReportViewSet

router = DefaultRouter()
router.register(r'', GroupDailyReportViewSet, basename='dailyreport')

urlpatterns = [
    path('', include(router.urls)),
]