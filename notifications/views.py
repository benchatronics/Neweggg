# =========================================================
# NOTIFICATION VIEWS
# notifications/views.py
# =========================================================



from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from notifications.models import (
    Notification
)


from django.utils import timezone

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import (
    IsAuthenticated
)
from rest_framework import status

from notifications.models import (

    Notification,

    NotificationPreference,

    DeviceToken,
)

from notifications.serializers import (

    NotificationSerializer,

    MarkNotificationReadSerializer,

    DeviceTokenSerializer,

    NotificationPreferenceSerializer,
)


# =========================================================
# NOTIFICATIONS
# =========================================================

class NotificationAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request
    ):

        queryset = Notification.objects.filter(
            user=request.user
        )

        serializer = (
            NotificationSerializer(

                queryset,

                many=True

            )
        )

        unread_count = queryset.filter(
            is_read=False
        ).count()

        return Response(

            {

                'success': True,

                'unread_count': unread_count,

                'results': serializer.data,

            }

        )


# =========================================================
# MARK READ
# =========================================================

class MarkNotificationReadAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def post(
        self,
        request
    ):

        serializer = (
            MarkNotificationReadSerializer(
                data=request.data
            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        try:

            notification = Notification.objects.get(

                id=serializer.validated_data[
                    'notification_id'
                ],

                user=request.user,

            )

        except Notification.DoesNotExist:

            return Response(

                {

                    'success': False,

                    'message': (
                        'Notification not found.'
                    ),

                },

                status=status.HTTP_404_NOT_FOUND

            )

        notification.is_read = True

        notification.read_at = (
            timezone.now()
        )

        notification.save()

        return Response(

            {

                'success': True,

                'message': (
                    'Notification marked read.'
                ),

            }

        )


# =========================================================
# MARK ALL READ
# =========================================================

class MarkAllNotificationsReadAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def post(
        self,
        request
    ):

        Notification.objects.filter(

            user=request.user,

            is_read=False,

        ).update(

            is_read=True,

            read_at=timezone.now(),

        )

        return Response(

            {

                'success': True,

                'message': (
                    'All notifications marked read.'
                ),

            }

        )


# =========================================================
# DELETE NOTIFICATION
# =========================================================

class DeleteNotificationAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def delete(
        self,
        request,
        notification_id
    ):

        try:

            notification = Notification.objects.get(

                id=notification_id,

                user=request.user,

            )

        except Notification.DoesNotExist:

            return Response(

                {

                    'success': False,

                    'message': (
                        'Notification not found.'
                    ),

                },

                status=status.HTTP_404_NOT_FOUND

            )

        notification.delete()

        return Response(

            {

                'success': True,

                'message': (
                    'Notification deleted.'
                ),

            }

        )


# =========================================================
# DEVICE TOKEN
# =========================================================

class DeviceTokenAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request
    ):

        queryset = DeviceToken.objects.filter(
            user=request.user
        )

        serializer = (
            DeviceTokenSerializer(

                queryset,

                many=True

            )
        )

        return Response(

            {

                'success': True,

                'results': serializer.data,

            }

        )

    def post(
        self,
        request
    ):

        serializer = (
            DeviceTokenSerializer(
                data=request.data
            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        token, created = (
            DeviceToken.objects.get_or_create(

                user=request.user,

                token=serializer.validated_data[
                    'token'
                ],

                defaults={

                    'device_type': (
                        serializer.validated_data[
                            'device_type'
                        ]
                    ),

                }

            )
        )

        response_serializer = (
            DeviceTokenSerializer(
                token
            )
        )

        return Response(

            {

                'success': True,

                'data': (
                    response_serializer.data
                ),

            }

        )


# =========================================================
# NOTIFICATION PREFERENCES
# =========================================================

class NotificationPreferenceAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request
    ):

        preference, created = (
            NotificationPreference.objects.get_or_create(
                user=request.user
            )
        )

        serializer = (
            NotificationPreferenceSerializer(
                preference
            )
        )

        return Response(

            {

                'success': True,

                'data': serializer.data,

            }

        )

    def patch(
        self,
        request
    ):

        preference, created = (
            NotificationPreference.objects.get_or_create(
                user=request.user
            )
        )

        serializer = (
            NotificationPreferenceSerializer(

                preference,

                data=request.data,

                partial=True

            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        serializer.save()

        return Response(

            {

                'success': True,

                'data': serializer.data,

            }

        )


@login_required
def notification_list_view(
    request
):

    notifications = (

        Notification.objects

        .filter(
            user=request.user
        )

        .order_by(
            "-created_at"
        )

    )

    return render(

        request,

        "notifications/list.html",

        {

            "notifications":
            notifications

        },

    )