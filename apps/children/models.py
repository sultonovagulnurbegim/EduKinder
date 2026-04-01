from django.db import models
from apps.users.models import User
from apps.employees.models import Employee
from apps.groups.models import Group
from apps.kindergartens.models import Kindergarten


class Child(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    age = models.IntegerField()
    group_id = models.IntegerField()
    kindergarten = models.ForeignKey(
        Kindergarten,
        on_delete=models.CASCADE,
        related_name='children',
        null=True,
        blank=True
    )
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='child_profile'
    )
    parent = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        related_name='parent_children',
        limit_choices_to={'role__in': ['parent', 'both']}
    )
    teacher = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        related_name='teacher_children',
        limit_choices_to={'role__in': ['teacher', 'both']}
    )
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    groups = models.ManyToManyField(
        Group,
        blank=True,
        related_name='child_groups'
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def sort(self):
        return f"{self.age} {self.group_id}"

    class Meta:
        verbose_name = "Child"
        verbose_name_plural = "Children"
        ordering = ['-created_at']