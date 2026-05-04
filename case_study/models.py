from django.db import models


class CaseStudy(models.Model):
    title = models.CharField(
        max_length=255
    )

    industry = models.CharField(
        max_length=255,
        help_text="e.g. Logistics, Energy, Manufacturing"
    )

    challenge = models.TextField(
        help_text="What problem did the client face?"
    )

    solution = models.TextField(
        help_text="How was the problem solved?"
    )

    result_metrics = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        help_text="Comma separated values (e.g. 40% Cost Saved, 99.8% Uptime)"
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Case Study"
        verbose_name_plural = "Case Studies"

    def __str__(self):
        return self.title