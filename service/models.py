from django.db import models
from category.models import Category

class Service(models.Model):
    service_id = models.SlugField(
        max_length=100,
        unique=True,
        help_text="Unique ID (no spaces), e.g. gps-tracking"
    )

    service_name = models.CharField(
        max_length=255
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='services'
    )

    short_description = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        help_text="Short tagline or one-liner"
    )

    description = models.TextField(
        blank=True,
        null=True,
        help_text="Full service description"
    )

    icon = models.ImageField(
        upload_to='services/icons/',
        blank=True,
        null=True,
        help_text="Small icon for cards/UI"
    )

    image = models.ImageField(
        upload_to='services/images/',
        blank=True,
        null=True,
        help_text="Main service image"
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['service_name']
        verbose_name = "Service"
        verbose_name_plural = "Services"

    def __str__(self):
        return f"{self.service_name} ({self.service_id})"

    def save(self, *args, **kwargs):
        self.service_id = self.service_id.lower()
        super().save(*args, **kwargs)