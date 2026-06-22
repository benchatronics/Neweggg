# =========================================================
# NOTIFICATION SERIALIZERS
# notifications/serializers.py
# =========================================================

from rest_framework import serializers

from notifications.models import (

    Notification,

    NotificationPreference,

    DeviceToken,
)


# =========================================================
# NOTIFICATION SERIALIZER
# =========================================================

class NotificationSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = Notification

        fields = [

            'id',

            'notification_type',

            'title',

            'message',

            'is_read',

            'read_at',

            'created_at',

        ]


# =========================================================
# MARK READ
# =========================================================

class MarkNotificationReadSerializer(
    serializers.Serializer
):

    notification_id = serializers.UUIDField()


# =========================================================
# DEVICE TOKEN
# =========================================================

class DeviceTokenSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = DeviceToken

        fields = [

            'id',

            'device_type',

            'token',

            'is_active',

            'created_at',

        ]


# =========================================================
# NOTIFICATION PREFERENCE
# =========================================================

class NotificationPreferenceSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = NotificationPreference

        fields = [

            'email_notifications',

            'push_notifications',

            'order_notifications',

            'wallet_notifications',

            'seller_notifications',

            'security_notifications',

            'promotion_notifications',

        ]