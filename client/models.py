from django.db import models


class Client(models.Model):
    client_name = models.CharField(
        max_length=255
    )

    logo_url = models.URLField(
        blank=True,
        null=True,
        help_text="Direct URL to the client's logo image"
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['client_name']
        verbose_name = "Client"
        verbose_name_plural = "Clients"

    def __str__(self):
        return self.client_names