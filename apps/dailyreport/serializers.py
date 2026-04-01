from rest_framework import serializers
from .models import GroupDailyReport


class GroupDailyReportSerializer(serializers.ModelSerializer):
    group_name = serializers.CharField(source='group.name', read_only=True)
    teacher_name = serializers.CharField(source='teacher.user.get_full_name', read_only=True)
    children_list = serializers.SerializerMethodField()

    class Meta:
        model = GroupDailyReport
        fields = [
            'id', 'group', 'group_name', 'teacher', 'teacher_name', 'date',
            'activities_summary', 'meal_summary', 'nap_summary',
            'important_events', 'individual_notes', 'photos',
            'present_count', 'absent_count', 'is_approved',
            'children_list', 'created_at', 'updated_at'
        ]
        read_only_fields = ['date', 'created_at', 'updated_at']

    def get_children_list(self, obj):
        children = obj.group.children.filter(is_active=True)
        result = []
        for child in children:
            result.append({
                'id': child.id,
                'full_name': child.full_name,
                'note': obj.get_individual_note(child.id)
            })
        return result

    def validate(self, data):
        group = data.get('group')
        present = data.get('present_count', 0)
        absent = data.get('absent_count', 0)
        total_children = group.children.filter(is_active=True).count()

        if present + absent != total_children:
            raise serializers.ValidationError(
                f"The sum of those who came and those who did not come ({present + absent}) "
                f"must be equal to the number of children in the group ({total_children})"
            )
        return data

    def create(self, validated_data):
        validated_data['teacher'] = self.context['request'].user.employee
        return super().create(validated_data)