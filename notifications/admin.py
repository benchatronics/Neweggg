# =========================================================
# NOTIFICATION ADMIN
# notifications/admin.py
# =========================================================

from django.contrib import admin

from notifications.models import (

    Notification,

    NotificationPreference,

    DeviceToken,
)


# =========================================================
# NOTIFICATION ADMIN
# =========================================================

@admin.register(Notification)
class NotificationAdmin(
    admin.ModelAdmin
):

    list_display = [

        'user',

        'notification_type',

        'title',

        'is_read',

        'created_at',

    ]

    list_filter = [

        'notification_type',

        'is_read',

    ]

    search_fields = [

        'user__username',

        'title',

    ]


# =========================================================
# NOTIFICATION PREFERENCE ADMIN
# =========================================================

@admin.register(NotificationPreference)
class NotificationPreferenceAdmin(
    admin.ModelAdmin
):

    list_display = [

        'user',

        'email_notifications',

        'push_notifications',

        'created_at',

    ]


# =========================================================
# DEVICE TOKEN ADMIN
# =========================================================

@admin.register(DeviceToken)
class DeviceTokenAdmin(
    admin.ModelAdmin
):

    list_display = [

        'user',

        'device_type',

        'is_active',

        'created_at',

    ]

    list_filter = [

        'device_type',

        'is_active',

    ]