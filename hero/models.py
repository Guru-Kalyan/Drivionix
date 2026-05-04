from django.db import models


class HeroSection(models.Model):
    badge_text = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        help_text="Small label above the headline"
    )

    headline_before_accent = models.CharField(
        max_length=255,
        help_text="Text before the highlighted (accent) part"
    )

    accent_text = models.CharField(
        max_length=255,
        help_text="Highlighted text in the headline"
    )

    headline_after_accent = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        help_text="Text after the highlighted (accent) part"
    )

    subtitle = models.TextField(
        blank=True,
        null=True,
        help_text="Subtitle or description below the headline"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    is_active = models.BooleanField(
        default=True,
        help_text="Use this to control which hero section is active"
    )

    class Meta:
        verbose_name = "Hero Section"
        verbose_name_plural = "Hero Sections"

    def __str__(self):
        return f"Hero Section - {self.headline_before_accent} {self.accent_text}"