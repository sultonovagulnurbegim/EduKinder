from django.db import models
from apps.groups.models import Group
from apps.employees.models import Employee


class GroupDailyReport(models.Model):
    group = models.ForeignKey(
        Group,
        on_delete=models.CASCADE,
        related_name='daily_reports'
    )
    teacher = models.ForeignKey(
        Employee,
        on_delete=models.SET_NULL,
        null=True,
        related_name='daily_reports',
        limit_choices_to={'role__in': ['teacher', 'both']}
    )
    date = models.DateField(
        auto_now_add=True,
        verbose_name="Data"
    )

    activities_summary = models.TextField(
        verbose_name="Today's training"
    )

    meal_summary = models.TextField(
        blank=True,
        verbose_name="Eating"
    )

    nap_summary = models.TextField(
        blank=True,
        verbose_name="Daytime sleep"
    )

    important_events = models.TextField(
        blank=True,
        verbose_name="Important events"
    )

    individual_notes = models.JSONField(
        default=dict,
        blank=True,
        verbose_name="Individual notes"
    )

    photos = models.JSONField(
        default=list,
        blank=True,
        verbose_name="Photo"
    )

    present_count = models.PositiveSmallIntegerField(
        default=0,
        verbose_name="Number of children arriving"
    )
    absent_count = models.PositiveSmallIntegerField(
        default=0,
        verbose_name="Number of children who did not come"
    )

    is_approved = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Group daily report"
        unique_together = ['group', 'date']
        ordering = ['-date']

    def __str__(self):
        return f"{self.group.name} - {self.date}"

    def get_individual_note(self, child_id):
        return self.individual_notes.get(str(child_id), None)

    def add_individual_note(self, child_id, note):
        notes = dict(self.individual_notes)
        notes[str(child_id)] = note
        self.individual_notes = notes
        self.save()

    def add_photo(self, photo_url):
        photos = list(self.photos)
        photos.append(photo_url)
        self.photos = photos
        self.save()