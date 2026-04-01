from rest_framework import serializers
from apps.groups.models import Group
from apps.kindergartens.serializers import KindergartenSerializer

class GroupSerializer(serializers.ModelSerializer):
    children_count = serializers.IntegerField(read_only=True)
    free_places = serializers.IntegerField(read_only=True)
    teacher_name = serializers.CharField(source='teacher.full_name', read_only=True)
    assistant_name = serializers.CharField(source='assistant.full_name', read_only=True)
    kindergarten_name = serializers.CharField(source='kindergarten.name', read_only=True)
    kindergarten_detail = KindergartenSerializer(source='kindergarten', read_only=True)

    class Meta:
        model = Group
        fields = [
            'id', 'name', 'room_number', 'capacity', 'age_group',
            'teacher', 'teacher_name', 'assistant', 'assistant_name',
            'children', 'children_count', 'free_places',
            'kindergarten', 'kindergarten_name', 'kindergarten_detail',
            'is_active', 'notes', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'children_count',
                            'free_places', 'teacher_name', 'assistant_name']

    def get_children_details(self, obj):
        return [
            {
                'id': child.id,
                'full_name': f"{child.first_name} {child.last_name}"
            }
            for child in obj.children.all()[:5]
        ]

    def validate(self, data):
        if data.get('capacity', 0) <= 0:
            raise serializers.ValidationError(
                {"capacity": "The number of seats must be greater than 0."}
            )
        if self.instance:
            exists = Group.objects.filter(
                name=data.get('name', self.instance.name),
                age_group=data.get('age_group', self.instance.age_group)
            ).exclude(id=self.instance.id).exists()
        else:
            exists = Group.objects.filter(
                name=data.get('name'),
                age_group=data.get('age_group')
            ).exists()
        if exists:
            raise serializers.ValidationError(
                "This name and age group already exists."
            )
        return data

    def validate_teacher(self, value):
        if value and value.role not in ['teacher', 'both']:
            raise serializers.ValidationError(
                "Only an employee with the role of teacher or both can become a teacher."
            )
        return value

    def validate_assistant(self, value):
        if value and value.role not in ['assistant', 'teacher', 'both']:
            raise serializers.ValidationError(
                "Only an employee with the role of assistant, teacher, or both can be an assistant."
            )
        return value
