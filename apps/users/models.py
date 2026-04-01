from django.contrib.auth.models import AbstractUser
from django.db import models
from apps.kindergartens.models import Kindergarten


class User(AbstractUser):
    phone = models.CharField(max_length=12)
    avatar = models.ImageField(upload_to='avatars/',
                               null=True,
                               blank=True)
    USER_TYPES = [
        ('employee', 'Employee'),
        ('parent', 'Parent'),
        ('kindergarten_admin', 'Kindergarten_admin'),
        ('both', 'Both'),
        ('manager', 'Manager'),
    ]
    user_type = models.CharField(max_length=20,
                                 choices=USER_TYPES,
                                 default='employee')

    kindergarten = models.ForeignKey(
        Kindergarten,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='users',
    )

    def __str__(self):
        return f"{self.username or self.phone}"
