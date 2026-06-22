# =========================================================
# NOTIFICATION URLS
# notifications/urls.py
# =========================================================

from django.urls import path

from . import views

from notifications.views import (

    NotificationAPIView,

    MarkNotificationReadAPIView,

    MarkAllNotificationsReadAPIView,

    DeleteNotificationAPIView,

    DeviceTokenAPIView,

    NotificationPreferenceAPIView,

)

app_name = "notifications"

urlpatterns = [

    # =====================================================
    # HTML NOTIFICATION PAGE
    # =====================================================

    path(

        "",

        views.notification_list_view,

        name="list",

    ),

    # =====================================================
    # NOTIFICATION API
    # =====================================================

    path(

        "api/",

        NotificationAPIView.as_view(),

        name="notifications-api",

    ),

    # =====================================================
    # MARK READ
    # =====================================================

    path(

        "api/read/",

        MarkNotificationReadAPIView.as_view(),

        name="mark-notification-read",

    ),

    # =====================================================
    # MARK ALL READ
    # =====================================================

    path(

        "api/read-all/",

        MarkAllNotificationsReadAPIView.as_view(),

        name="mark-all-notifications-read",

    ),

    # =====================================================
    # DELETE NOTIFICATION
    # =====================================================

    path(

        "api/<uuid:notification_id>/delete/",

        DeleteNotificationAPIView.as_view(),

        name="delete-notification",

    ),

    # =====================================================
    # DEVICE TOKENS
    # =====================================================

    path(

        "api/devices/",

        DeviceTokenAPIView.as_view(),

        name="device-tokens",

    ),

    # =====================================================
    # NOTIFICATION PREFERENCES
    # =====================================================

    path(

        "api/preferences/",

        NotificationPreferenceAPIView.as_view(),

        name="notification-preferences",

    ),

]