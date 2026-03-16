from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator

class Subject(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, default='')

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class GradableActivity(models.Model):
    ACTIVITY_TYPES = [
        ('homework', 'Homework'),
        ('activity', 'Activity'),
        ('quick_test', 'Quick Test'),
        ('midterm', 'Midterm'),
        ('final', 'Final'),
        ('project', 'Project'),
        ('other', 'Other'),
    ]

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name='activities',
    )
    activity_type = models.CharField(max_length=20, choices=ACTIVITY_TYPES)
    grade = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    date = models.DateField()
    notes = models.TextField(blank=True, default='')

    class Meta:
        ordering = ['-date']
        verbose_name_plural = 'Gradable activities'

    def __str__(self):
        return f"{self.get_activity_type_display()} — {self.grade}"
