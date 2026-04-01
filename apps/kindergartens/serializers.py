# apps/kindergartens/serializers.py
from drf_spectacular.utils import extend_schema_field
from rest_framework import serializers
from .models import Kindergarten, Region, District

class RegionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Region
        fields = ['id', 'name']

class DistrictSerializer(serializers.ModelSerializer):
    region_name = serializers.CharField(source='region.name', read_only=True)

    class Meta:
        model = District
        fields = ['id', 'name', 'region', 'region_name']

class KindergartenSerializer(serializers.ModelSerializer):
    location = serializers.SerializerMethodField()
    monthly_fee = serializers.SerializerMethodField()
    is_full_status = serializers.SerializerMethodField()
    region_detail = RegionSerializer(source='region', read_only=True)
    district_detail = DistrictSerializer(source='district', read_only=True)

    class Meta:
        model = Kindergarten
        fields = [
            'id', 'name', 'license_number',
            'region', 'district', 'region_detail', 'district_detail',
            'address', 'phone',
            'work_start_time', 'work_end_time',
            'capacity', 'custom_price',
            'status', 'location', 'monthly_fee', 'is_full_status',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']

    @extend_schema_field(serializers.CharField())
    def get_location(self, obj):
        return obj.get_location()

    @extend_schema_field(serializers.FloatField())
    def get_monthly_fee(self, obj):
        return obj.get_monthly_fee()

    @extend_schema_field(serializers.BooleanField())
    def get_is_full_status(self, obj):
        return obj.is_full()