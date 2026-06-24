from django.conf import settings
from django.db import models


class Conversation(models.Model):

    STATUS_CHOICES = (
        ("open", "Open"),
        ("closed", "Closed"),
    )

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="chat_conversations",
        null=True,
        blank=True,
    )

    assigned_staff = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_chat_conversations",
    )

    customer_typing = models.BooleanField(
    default=False
    )
    staff_typing = models.BooleanField(
    default=False
    )

    # ==========================================
    # GUEST SUPPORT
    # ==========================================

    guest_token = models.CharField(
        max_length=100,
        unique=True,
        blank=True,
        null=True,
    )

    guest_name = models.CharField(
        max_length=150,
        blank=True,
        null=True,
    )

    guest_email = models.EmailField(
        blank=True,
        null=True,
    )

    guest_phone = models.CharField(
        max_length=30,
        blank=True,
        null=True,
    )

    contact_collected = models.BooleanField(
        default=False
    )

    # ==========================================
    # STATUS
    # ==========================================

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="open",
    )

    unread_customer = models.PositiveIntegerField(
        default=0
    )

    unread_staff = models.PositiveIntegerField(
        default=0
    )

    last_message_at = models.DateTimeField(
        auto_now=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        ordering = [
            "-last_message_at"
        ]

    def __str__(self):

        if self.customer:

            return self.customer.username

        if self.guest_name:

            return self.guest_name

        return f"Guest #{self.id}"


class Message(models.Model):

    conversation = models.ForeignKey(
        Conversation,
        on_delete=models.CASCADE,
        related_name="messages",
    )

    sender = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )

    guest_name = models.CharField(
        max_length=150,
        blank=True,
        null=True,
    )

    body = models.TextField()

    is_read = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        ordering = [
            "created_at"
        ]

    def __str__(self):

        return f"Message #{self.id}"


class Attachment(models.Model):

    message = models.ForeignKey(
        Message,
        on_delete=models.CASCADE,
        related_name="attachments",
    )

    file = models.FileField(
        upload_to="chat/"
    )

    original_name = models.CharField(
        max_length=255,
        blank=True,
        null=True,
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return (
            self.original_name
            or
            self.file.name
        )