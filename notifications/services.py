# notifications/services.py

from django.core.mail import send_mail
from django.conf import settings

from notifications.models import (
    Notification,
    NotificationPreference,
)


def create_notification(

    *,

    user,

    notification_type,

    title,

    message,

    send_email=False,

):

    notification = Notification.objects.create(

        user=user,

        notification_type=notification_type,

        title=title,

        message=message,

    )

    if send_email:

        try:

            preference = (

                NotificationPreference.objects

                .get(user=user)

            )

            if preference.email_notifications:

                send_mail(

                    subject=title,

                    message=message,

                    from_email=settings.DEFAULT_FROM_EMAIL,

                    recipient_list=[user.email],

                    fail_silently=True,

                )

        except NotificationPreference.DoesNotExist:

            pass

    return notification