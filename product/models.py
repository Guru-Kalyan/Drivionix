from django.db import models
from category.models import Category

# ---------------- PRODUCT ---------------- #

class Product(models.Model):
    product_name = models.CharField(max_length=255)

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='products'
    )

    short_description = models.TextField(
        blank=True,
        null=True,
        help_text="Card text"
    )

    product_brief = models.TextField(
        blank=True,
        null=True,
        help_text="Detail page intro"
    )

    tags = models.CharField(
        max_length=255,
        blank=True,
        null=True,
        help_text="Comma separated tags"
    )

    hero_image = models.ImageField(
        upload_to='products/hero/',
        blank=True,
        null=True
    )

    showcase_image = models.ImageField(
        upload_to='products/showcase/',
        blank=True,
        null=True
    )

    datasheet_url = models.URLField(
        blank=True,
        null=True
    )

    user_manual_url = models.URLField(
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.product_name


# ---------------- SPECIFICATIONS ---------------- #

class ProductSpecification(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='specifications'
    )

    label = models.CharField(max_length=255)
    value = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.label}: {self.value}"


# ---------------- APPLICATIONS ---------------- #

class ProductApplication(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name='applications'
    )

    name = models.CharField(max_length=255)

    image = models.ImageField(
        upload_to='products/applications/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name