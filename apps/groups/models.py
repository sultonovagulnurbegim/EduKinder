from django.db import models
from apps.employees.models import Employee
from apps.kindergartens.models import Kindergarten


class Group(models.Model):
    name = models.CharField(max_length=50, verbose_name="Group name")
    kindergarten = models.ForeignKey(
        Kindergarten,
        on_delete=models.CASCADE,
        related_name='groups',
        verbose_name="Kindergarten",
        null=True,
        blank=True
    )

    room_number = models.IntegerField(verbose_name="Room_number", null=True, blank=True)
    capacity = models.IntegerField(verbose_name="capacity", default=10)
    age_group = models.CharField(
        max_length=20,
        choices=[
            ('3-4', '3-4 age'),
            ('4-5', '4-5 age'),
            ('5-6', '5-6 age'),
        ],
        verbose_name="Age group"
    )
    teacher = models.ForeignKey(
        Employee,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='groups_as_teacher',
        limit_choices_to={'role__in': ['teacher', 'both']},
        verbose_name="Teacher"
    )

    assistant = models.ForeignKey(
        Employee,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='groups_as_assistant',
        limit_choices_to={'role__in': ['assistant', 'teacher', 'both']},
        verbose_name="Assistant"
    )

    children = models.ManyToManyField(
        'children.Child',
        blank=True,
        related_name='child_groups'
    )

    is_active = models.BooleanField(default=True, verbose_name="Active")
    notes = models.TextField(blank=True, null=True, verbose_name="Comment")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.age_group})"

    @property
    def child_count(self):
        return self.children.count()

    @property
    def free_places(self):
        return self.capacity - self.children.count()

    class Meta:
        verbose_name = "Group"
        verbose_name_plural = "Groups"
        ordering = ['name']
        unique_together = ['name', 'age_group']