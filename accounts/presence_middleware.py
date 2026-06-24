from django.utils import timezone

from .models import UserPresence


class UserPresenceMiddleware:

    def __init__(
        self,
        get_response
    ):
        self.get_response = get_response

    def __call__(
        self,
        request
    ):

        if (
            request.user.is_authenticated
            and
            request.user.is_staff
        ):

            UserPresence.objects.update_or_create(
                user=request.user,
                defaults={
                    "last_seen": timezone.now()
                }
            )

        return self.get_response(
            request
        )