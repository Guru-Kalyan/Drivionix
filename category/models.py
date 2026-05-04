from django.db import models


class Category(models.Model):
    category_id = models.SlugField(
        max_length=100,
        unique=True,
        help_text="Unique ID (no spaces), e.g. telematics"
    )

    category_name = models.CharField(
        max_length=255
    )

    tagline = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    card_image = models.ImageField(
        upload_to='category/cards/',
        blank=True,
        null=True
    )

    hero_image = models.ImageField(
        upload_to='category/hero/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['category_name']
        verbose_name = "Category"
        verbose_name_plural = "Categories"

    def __str__(self):
        return f"{self.category_name} ({self.category_id})"