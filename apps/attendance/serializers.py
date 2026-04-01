from rest_framework import serializers
from apps.attendance.models import Attendance
from apps.children.models import Child


class AttendanceSerializer(serializers.ModelSerializer):
    child_name = serializers.CharField(source='child.full_name', read_only=True)
    group_name = serializers.CharField(source='group.name', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)

    class Meta:
        model = Attendance
        fields = [
            'id', 'child', 'child_name', 'group', 'group_name',
            'date', 'status', 'status_display',
            'check_in_time', 'check_out_time', 'note'
        ]
        read_only_fields = ['id']

    def validate(self, data):
        child = data.get('child')
        group = data.get('group')
        date = data.get('date')
        status = data.get('status')
        check_in_time = data.get('check_in_time')
        check_out_time = data.get('check_out_time')

        if child and group and child.group != group:
            raise serializers.ValidationError(
                f"{child.full_name} does not belong to this group"
            )

        if child and date:
            exists = Attendance.objects.filter(
                child=child,
                date=date
            ).exclude(id=self.instance.id if self.instance else None).exists()

            if exists:
                raise serializers.ValidationError(
                    f"Attendance already exists for {child.full_name} on {date}"
                )

        if check_in_time and check_out_time and check_in_time >= check_out_time:
            raise serializers.ValidationError(
                "Departure time must be after arrival time"
            )

        if status == 'absent' and (check_in_time or check_out_time):
            raise serializers.ValidationError(
                "Time should not be entered for a child who does not show up"
            )

        return data

class ChildSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(read_only=True)
    group_name = serializers.CharField(source='group.name', read_only=True)

    class Meta:
        model = Child
        fields = ['id', 'first_name', 'last_name', 'full_name', 'age',
                  'group', 'group_name', 'is_active']

    def validate(self, data):
        return data