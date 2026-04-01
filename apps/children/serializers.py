from rest_framework import serializers
from apps.children.models import Child
from apps.employees.models import Employee
from apps.kindergartens.serializers import KindergartenSerializer


class ChildSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(read_only=True)
    parent_name = serializers.CharField(read_only=True)
    teacher_name = serializers.CharField(read_only=True)

    parent = serializers.PrimaryKeyRelatedField(
        queryset=Employee.objects.filter(role__in=['parent', 'both']),
        required=True
    )
    teacher = serializers.PrimaryKeyRelatedField(
        queryset=Employee.objects.filter(role__in=['teacher', 'both']),
        required=True
    )

    user = serializers.PrimaryKeyRelatedField(read_only=True)
    kindergarten_name = serializers.CharField(source='kindergarten.name', read_only=True)
    kindergarten_detail = KindergartenSerializer(source='kindergarten', read_only=True)

    class Meta:
        model = Child
        fields = [
            'id', 'first_name', 'last_name', 'full_name', 'age',
            'group_id', 'user', 'kindergarten', 'kindergarten_name', 'kindergarten_detail',
            'parent', 'teacher',
            'parent_name', 'teacher_name', 'avatar', 'is_active',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'user']

    def validate_age(self, value):
        if value < 3 or value > 6:
            raise serializers.ValidationError("Must be between 3 and 6 years old")
        return value

    def create(self, validated_data):
        request = self.context.get('request')
        if request and request.user:
            validated_data['user'] = request.user
        return super().create(validated_data)


class ChildListSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(read_only=True)

    class Meta:
        model = Child
        fields = ['id', 'full_name', 'age', 'group_id', 'is_active']


class ChildDetailSerializer(serializers.ModelSerializer):
    parent_info = serializers.SerializerMethodField()
    teacher_info = serializers.SerializerMethodField()

    class Meta:
        model = Child
        fields = '__all__'

    def get_parent_info(self, obj):
        if obj.parent:
            return {
                'id': obj.parent.id,
                'full_name': obj.parent.full_name,
                'phone': obj.parent.phone
            }
        return None

    def get_teacher_info(self, obj):
        if obj.teacher:
            return {
                'id': obj.teacher.id,
                'full_name': obj.teacher.full_name,
                'job_title': obj.teacher.job_title
            }
        return None