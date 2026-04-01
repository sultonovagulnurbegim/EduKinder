from django.db import models
from django.contrib.auth.models import AbstractUser
from apps.users.models import User
from apps.kindergartens.models import Kindergarten

class Employee(models.Model):
    user = models.OneToOneField(User,
                                on_delete=models.CASCADE,
                                related_name='employee_profile')
    kindergarten = models.ForeignKey(
        Kindergarten,
        on_delete=models.CASCADE,
        related_name='employees',
        null=True,
        blank=True
    )
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    job_title = models.CharField(max_length=50)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    ROLE_CHOICES = [
        ('employee', 'Employee'),
        ('manager', 'Manager'),
        ('teacher', 'Teacher'),
        ('director', 'Director'),
        ('assistant', 'Assistant'),
        ('nurse', 'Nurse'),
        ('cook', 'Cook'),
        ('cleaner', 'Cleaner'),
        ('parent', 'Parent'),
        ('both', 'Both'),

    ]
    role = models.CharField(max_length=20,
                            choices=ROLE_CHOICES,
                            default='employee')

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name}"

    @property
    def full_name(self):
        return f"{self.user.first_name} {self.user.last_name}"

    @property
    def phone(self):
        return self.user.phone
