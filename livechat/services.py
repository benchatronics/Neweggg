import uuid

from django.contrib.auth.models import User

from .models import Conversation


def get_or_create_conversation(request):

    # ==========================================
    # LOGGED IN CUSTOMER
    # ==========================================

    if request.user.is_authenticated:

        conversation = (
            Conversation.objects
            .filter(
                customer=request.user,
                status="open"
            )
            .first()
        )

        if conversation:
            return conversation

        assigned_staff = None

        if hasattr(
            request.user,
            "customer_profile"
        ):
            assigned_staff = (
                request.user
                .customer_profile
                .assigned_staff
            )

        return Conversation.objects.create(
            customer=request.user,
            assigned_staff=assigned_staff,
        )

    # ==========================================
    # GUEST VISITOR
    # ==========================================

    guest_token = request.session.get(
        "guest_chat_token"
    )

    if guest_token:

        conversation = (
            Conversation.objects
            .filter(
                guest_token=guest_token,
                status="open"
            )
            .first()
        )

        if conversation:
            return conversation

    guest_token = str(
        uuid.uuid4()
    )

    request.session[
        "guest_chat_token"
    ] = guest_token

    assigned_staff = (
        User.objects
        .filter(
            is_staff=True,
            is_active=True
        )
        .first()
    )

    return Conversation.objects.create(
        guest_token=guest_token,
        assigned_staff=assigned_staff,
    )