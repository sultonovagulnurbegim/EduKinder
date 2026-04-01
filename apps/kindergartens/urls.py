from django.urls import path, include
from rest_framework.routers import DefaultRouter
from apps.kindergartens.views import KindergartensViewSet

router = DefaultRouter()
router.register(r'', KindergartensViewSet, basename='kindergartens')

urlpatterns = [
    path('', include(router.urls)),
]