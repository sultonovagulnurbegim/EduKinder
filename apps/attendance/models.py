from django.db import models
from apps.children.models import Child
from apps.groups.models import Group


class Attendance(models.Model):
    STATUS_CHOICES = [
        ('present', "Present"),
        ('absent', "Absent"),
    ]

    child = models.ForeignKey(
        Child,
        on_delete=models.CASCADE,
        related_name='attendances'
    )
    group = models.ForeignKey(
        Group,
        on_delete=models.CASCADE,
        related_name='attendances'
    )
    date = models.DateField()
    status = models.CharField(
        choices=STATUS_CHOICES,
        max_length=20,
        default='present'
    )
    check_in_time = models.TimeField(null=True, blank=True)
    check_out_time = models.TimeField(null=True, blank=True)
    note = models.TextField(blank=True)

    class Meta:
        unique_together = ['child', 'date']
        ordering = ['-date']
        verbose_name = "Attendance"

    def __str__(self):
        return f"{self.child.full_name} - {self.date} - {self.get_status_display()}"