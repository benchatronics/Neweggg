# =========================================================
# NOTIFICATION MODELS
# notifications/models.py
# =========================================================

import uuid

from django.db import models
from django.conf import settings


# =========================================================
# NOTIFICATION
# =========================================================

class Notification(models.Model):
    TYPE_CHOICES = [

    ('system', 'System'),

    ('order', 'Order'),

    ('wallet', 'Wallet'),

    ('seller', 'Seller'),

    ('security', 'Security'),

    ('promotion', 'Promotion'),

    ('purchase_completed', 'Purchase Completed'),

    ('customer_notified', 'Customer Notified'),

    ('payment_required', 'Payment Required'),

    ('payment_received', 'Payment Received'),

    ('profit_awarded', 'Profit Awarded'),

]


    id = models.UUIDField(

        primary_key=True,

        default=uuid.uuid4,

        editable=False,

    )

    user = models.ForeignKey(

        settings.AUTH_USER_MODEL,

        on_delete=models.CASCADE,

        related_name='user_notifications',

    )

    notification_type = models.CharField(

        max_length=20,

        choices=TYPE_CHOICES,

        default='system',

    )

    title = models.CharField(
        max_length=255
    )

    message = models.TextField()

    is_read = models.BooleanField(
        default=False
    )

    read_at = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        db_table = 'notification'

        ordering = ['-created_at']

    def __str__(self):

        return (
            f"{self.user} - {self.title}"
        )


# =========================================================
# NOTIFICATION PREFERENCE
# =========================================================

class NotificationPreference(models.Model):

    id = models.UUIDField(

        primary_key=True,

        default=uuid.uuid4,

        editable=False,

    )

    user = models.OneToOneField(

        settings.AUTH_USER_MODEL,

        on_delete=models.CASCADE,

        related_name='notification_preferences',

    )

    email_notifications = models.BooleanField(
        default=True
    )

    push_notifications = models.BooleanField(
        default=True
    )

    order_notifications = models.BooleanField(
        default=True
    )

    wallet_notifications = models.BooleanField(
        default=True
    )

    seller_notifications = models.BooleanField(
        default=True
    )

    security_notifications = models.BooleanField(
        default=True
    )

    promotion_notifications = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        db_table = (
            'notification_preference'
        )

    def __str__(self):

        return (
            f"{self.user} Preferences"
        )


# =========================================================
# DEVICE TOKEN
# =========================================================

class DeviceToken(models.Model):

    DEVICE_CHOICES = [

        ('android', 'Android'),

        ('ios', 'iOS'),

        ('web', 'Web'),

    ]

    id = models.UUIDField(

        primary_key=True,

        default=uuid.uuid4,

        editable=False,

    )

    user = models.ForeignKey(

        settings.AUTH_USER_MODEL,

        on_delete=models.CASCADE,

        related_name='device_tokens',

    )

    device_type = models.CharField(

        max_length=20,

        choices=DEVICE_CHOICES,

    )

    token = models.TextField()

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        db_table = 'device_token'

        ordering = ['-created_at']

    def __str__(self):

        return (
            f"{self.user} - {self.device_type}"
        )