from django.db import models

from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType


class Language(models.Model):
    """
    Languages supported by the website.
    """

    name = models.CharField(
        max_length=100,
        unique=True,
    )

    code = models.CharField(
        max_length=10,
        unique=True,
        help_text="ISO 639-1 language code (en, fr, de, es, pt, th...)",
    )

    model_name = models.CharField(
        max_length=255,
        blank=True,
        help_text="HuggingFace MarianMT model name",
    )

    is_active = models.BooleanField(
        default=True,
    )

    is_default = models.BooleanField(
        default=False,
    )

    display_order = models.PositiveIntegerField(
        default=0,
    )

    flag = models.CharField(
        max_length=20,
        blank=True,
        help_text="Country flag emoji or icon class",
    )

    class Meta:
        ordering = [
            "display_order",
            "name",
        ]

    def __str__(self):
        return self.name


class Translation(models.Model):
    """
    Stores translations for ANY Django model.
    """

    STATUS_PENDING = "pending"
    STATUS_TRANSLATED = "translated"
    STATUS_FAILED = "failed"

    STATUS_CHOICES = [
        (STATUS_PENDING, "Pending"),
        (STATUS_TRANSLATED, "Translated"),
        (STATUS_FAILED, "Failed"),
    ]

    content_type = models.ForeignKey(
        ContentType,
        on_delete=models.CASCADE,
        related_name="translations",
    )

    object_id = models.PositiveBigIntegerField()

    content_object = GenericForeignKey(
        "content_type",
        "object_id",
    )

    language = models.ForeignKey(
        Language,
        on_delete=models.CASCADE,
        related_name="translations",
    )

    field_name = models.CharField(
        max_length=100,
    )

    # NEW
    source_text = models.TextField(
        blank=True,
        help_text="Original text that produced this translation.",
    )

    translated_text = models.TextField(
        blank=True,
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_PENDING,
    )

    is_auto_translated = models.BooleanField(
        default=True,
    )

    error_message = models.TextField(
        blank=True,
    )

    translated_at = models.DateTimeField(
        null=True,
        blank=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:
        ordering = [
            "language",
            "field_name",
        ]

        constraints = [
            models.UniqueConstraint(
                fields=[
                    "content_type",
                    "object_id",
                    "language",
                    "field_name",
                ],
                name="unique_translation",
            )
        ]

        indexes = [
            models.Index(
                fields=[
                    "content_type",
                    "object_id",
                ]
            ),
            models.Index(
                fields=[
                    "language",
                ]
            ),
            models.Index(
                fields=[
                    "status",
                ]
            ),
            models.Index(
                fields=[
                    "field_name",
                ]
            ),
            models.Index(
                fields=[
                    "content_type",
                    "object_id",
                    "language",
                    "field_name",
                ]
            ),
        ]

    def needs_retranslation(self, current_text):
        """
        Returns True if the source text has changed.
        """

        current_text = (current_text or "").strip()

        return (
            self.status != self.STATUS_TRANSLATED
            or self.source_text != current_text
        )

    def __str__(self):
        return (
            f"{self.content_object} | "
            f"{self.field_name} | "
            f"{self.language.code}"
        )