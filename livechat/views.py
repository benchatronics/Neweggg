from django.shortcuts import render
from django.contrib.admin.views.decorators import (
    staff_member_required
)
from django.db import models
from datetime import timedelta

from django.utils import timezone

from accounts.models import UserPresence

from django.core.mail import send_mail

from rest_framework.views import APIView
from rest_framework.response import Response

from .services import (
    get_or_create_conversation
)


from .models import (
    Conversation,
    Message,
    Attachment
)

from .serializers import (
    MessageSerializer
)

from rest_framework.authentication import (
    SessionAuthentication,
)

from rest_framework.permissions import (
    AllowAny,
)

from django.core.mail import send_mail
from django.conf import settings


from django.core.mail import send_mail
from django.conf import settings
from django.http import HttpResponse



# =========================================================
# TYPING STATUS
# =========================================================

class TypingStatusAPIView(
    APIView
):

    def post(
        self,
        request
    ):

        conversation_id = request.data.get(
            "conversation_id"
        )

        typing = request.data.get(
            "typing",
            False
        )

        conversation = (
            Conversation.objects.get(
                id=conversation_id
            )
        )

        if (
            request.user.is_authenticated
            and
            (
                request.user.is_staff
                or
                request.user.is_superuser
            )
        ):

            conversation.staff_typing = typing

        else:

            conversation.customer_typing = typing

        conversation.save(
            update_fields=[
                "staff_typing",
                "customer_typing",
            ]
        )

        return Response(
            {
                "success": True
            }
        )



class TypingStateAPIView(
    APIView
):

    def get(
        self,
        request,
        conversation_id
    ):

        conversation = (
            Conversation.objects.get(
                id=conversation_id
            )
        )

        return Response(
            {
                "customer_typing":
                conversation.customer_typing,

                "staff_typing":
                conversation.staff_typing,
            }
        )

# =========================================================
# SUPPORT STATUS
# =========================================================

class SupportStatusAPIView(
    APIView
):

    authentication_classes = []

    permission_classes = []

    def get(
        self,
        request
    ):

        online = (
            UserPresence.objects
            .filter(
                last_seen__gte=
                timezone.now()
                -
                timedelta(
                    minutes=5
                )
            )
            .exists()
        )

        return Response(
            {
                "online": online
            }
        )


def test_email(request):

    send_mail(
        "Live Chat Test",
        "Email system working.",
        settings.DEFAULT_FROM_EMAIL,
        [
            "mail.negofficial@gmail.com"
        ],
        fail_silently=False,
    )

    return HttpResponse(
        "Email sent"
    )


# =========================================================
# STAFF CONVERSATION
# =========================================================
@staff_member_required
def staff_conversation(
    request,
    conversation_id
):

    conversation = (
        Conversation.objects
        .select_related(
            "customer"
        )
        .get(
            id=conversation_id
        )
    )

    conversation.unread_staff = 0

    conversation.save(
        update_fields=[
            "unread_staff"
        ]
    )

    Message.objects.filter(
    conversation=conversation,
    is_read=False
    ).update(
        is_read=True
        )

    return render(
        request,
        "livechat/staff_chat.html",
        {
            "conversation": conversation
        }
    )


# =========================================================
# REOPEN CONVERSATION
# =========================================================

class ReopenConversationAPIView(
    APIView
):

    def post(
        self,
        request
    ):

        conversation_id = request.data.get(
            "conversation_id"
        )

        try:

            conversation = (
                Conversation.objects.get(
                    id=conversation_id
                )
            )

        except Conversation.DoesNotExist:

            return Response(
                {
                    "success": False,
                    "message": "Conversation not found."
                },
                status=404
            )

        conversation.status = "open"

        conversation.save(
            update_fields=[
                "status"
            ]
        )

        return Response(
            {
                "success": True,
                "message": (
                    "Conversation reopened."
                )
            }
        )


# =========================================================
# STAFF INBOX
# =========================================================
"""
@staff_member_required
def staff_inbox(request):

    # =====================================
    # SUPER ADMIN
    # =====================================

    if request.user.is_superuser:

        conversations = (
            Conversation.objects
            .filter(
                status="open"
            )
            .select_related(
                "customer",
                "assigned_staff"
            )
            .prefetch_related(
                "messages"
            )
            .order_by(
                "-unread_staff",
                "-last_message_at"
            )
        )

    # =====================================
    # STAFF
    # =====================================

    else:

        conversations = (
            Conversation.objects
            .filter(
                assigned_staff=request.user,
                status="open"
            )
            .select_related(
                "customer",
                "assigned_staff"
            )
            .prefetch_related(
                "messages"
            )
            .order_by(
                "-unread_staff",
                "-last_message_at"
            )
        )

    return render(
        request,
        "livechat/staff_inbox.html",
        {
            "conversations": conversations,
        }
    )
"""
# =========================================================
# STAFF INBOX
# =========================================================
@staff_member_required
def staff_inbox(request):

    search = request.GET.get(
        "search",
        ""
    ).strip()

    status = request.GET.get(
        "status",
        ""
    ).strip()

    # =====================================
    # DEFAULT QUERYSET (OPEN CHATS ONLY)
    # =====================================

    conversations = (
        Conversation.objects
        .filter(
            status="open"
        )
        .select_related(
            "customer",
            "assigned_staff"
        )
        .prefetch_related(
            "messages"
        )
    )

    # =====================================
    # SHOW CLOSED CHATS IF REQUESTED
    # =====================================

    if status == "closed":

        conversations = (
            Conversation.objects
            .filter(
                status="closed"
            )
            .select_related(
                "customer",
                "assigned_staff"
            )
            .prefetch_related(
                "messages"
            )
        )

    # =====================================
    # STAFF RESTRICTION
    # =====================================

    if not request.user.is_superuser:

        conversations = (
            conversations.filter(
                assigned_staff=request.user
            )
        )

    # =====================================
    # SEARCH
    # =====================================

    if search:

        conversations = (
            conversations.filter(

                models.Q(
                    customer__username__icontains=search
                )

                |

                models.Q(
                    customer__email__icontains=search
                )

                |

                models.Q(
                    guest_name__icontains=search
                )

                |

                models.Q(
                    guest_email__icontains=search
                )

                |

                models.Q(
                    guest_phone__icontains=search
                )

            )
        )

    # =====================================
    # EXTRA FILTERS
    # =====================================

    if status == "unread":

        conversations = (
            conversations.filter(
                unread_staff__gt=0
            )
        )

    elif status == "guest":

        conversations = (
            conversations.filter(
                customer__isnull=True
            )
        )

    elif status == "customer":

        conversations = (
            conversations.filter(
                customer__isnull=False
            )
        )

    conversations = (
        conversations.order_by(
            "-last_message_at"
        )
    )

    return render(
        request,
        "livechat/staff_inbox.html",
        {
            "conversations": conversations,
            "search": search,
            "status": status,
        }
    )


# =========================================================
# CUSTOMER / GUEST CHAT
# =========================================================



def chat_home(request):

    conversation = (
        get_or_create_conversation(
            request
        )
    )

    conversation.unread_customer = 0

    conversation.save(
        update_fields=[
            "unread_customer"
        ]
    )

    Message.objects.filter(
    conversation=conversation,
    is_read=False
    ).update(
        is_read=True
        )

    return render(
        request,
        "livechat/chat.html",
        {
            "conversation": conversation,
        }
    )



def notify_staff_new_message(
    conversation,
    message
):

    try:

        sender_name = "Guest"

        if message.sender:

            sender_name = (
                message.sender.username
            )

        elif message.guest_name:

            sender_name = (
                message.guest_name
            )

        subject = (
            f"New Live Chat Message "
            f"(#{conversation.id})"
        )

        body = f"""
New live chat message received.

Conversation ID:
{conversation.id}

Sender:
{sender_name}

Message:
{message.body}

Open dashboard to reply.
"""

        send_mail(
            subject,
            body,
            settings.DEFAULT_FROM_EMAIL,
            [
                "mail.negofficial@gmail.com"
            ],
            fail_silently=True,
        )

    except Exception:
        pass


# =========================================================
# SEND MESSAGE Api View
# =========================================================

class SendMessageAPIView(
    APIView
):

    authentication_classes = [
        SessionAuthentication
    ]

    permission_classes = [
        AllowAny
    ]

    def post(
        self,
        request
    ):

        conversation_id = request.data.get(
            "conversation_id"
        )

        body = (
            request.data.get(
                "body"
            )
            or
            ""
        ).strip()

        if not body:

            return Response(
                {
                    "success": False,
                    "message": "Message required."
                },
                status=400
            )

        # =====================================
        # GET CONVERSATION
        # =====================================

        try:

            conversation = (
                Conversation.objects.get(
                    id=conversation_id
                )
            )

        except Conversation.DoesNotExist:

            return Response(
                {
                    "success": False,
                    "message": "Conversation not found."
                },
                status=404
            )

        # =====================================
        # AUTO REOPEN CLOSED CHAT
        # =====================================

        if conversation.status == "closed":

            conversation.status = "open"

            conversation.save(
                update_fields=[
                    "status"
                ]
            )

        # =====================================
        # LOGGED-IN USER
        # =====================================

        if request.user.is_authenticated:

            message = Message.objects.create(
                conversation=conversation,
                sender=request.user,
                body=body,
            )

            if (
                conversation.customer
                and
                request.user == conversation.customer
            ):

                conversation.unread_staff += 1

            else:

                conversation.unread_customer += 1

        # =====================================
        # GUEST USER
        # =====================================

        else:

            guest_token = request.session.get(
                "guest_chat_token"
            )

            if (
                not guest_token
                or
                conversation.guest_token
                != guest_token
            ):

                return Response(
                    {
                        "success": False,
                        "message": "Access denied."
                    },
                    status=403
                )

            message = Message.objects.create(
                conversation=conversation,
                guest_name=(
                    conversation.guest_name
                    or
                    "Guest"
                ),
                body=body,
            )

            conversation.unread_staff += 1

        # =====================================
        # UPDATE COUNTERS
        # =====================================

        conversation.save(
            update_fields=[
                "unread_customer",
                "unread_staff",
                "last_message_at",
            ]
        )

        # =====================================
        # EMAIL NOTIFICATION
        # =====================================

        if not (
            request.user.is_authenticated
            and
            (
                request.user.is_staff
                or
                request.user.is_superuser
            )
        ):

            notify_staff_new_message(
                conversation,
                message
            )

        # =====================================
        # RESPONSE
        # =====================================

        return Response(
            {
                "success": True,
                "message": (
                    MessageSerializer(
                        message
                    ).data
                )
            }
        )

@staff_member_required
def archived_conversations(request):

    if request.user.is_superuser:

        conversations = (
            Conversation.objects
            .filter(
                status="closed"
            )
            .order_by(
                "-last_message_at"
            )
        )

    else:

        conversations = (
            Conversation.objects
            .filter(
                assigned_staff=request.user,
                status="closed"
            )
            .order_by(
                "-last_message_at"
            )
        )

    return render(
        request,
        "livechat/archive.html",
        {
            "conversations": conversations
        }
    )


class CloseConversationAPIView(
    APIView
):

    def post(
        self,
        request
    ):

        conversation_id = request.data.get(
            "conversation_id"
        )

        try:

            conversation = (
                Conversation.objects.get(
                    id=conversation_id
                )
            )

        except Conversation.DoesNotExist:

            return Response(
                {
                    "success": False,
                    "message": "Conversation not found."
                },
                status=404
            )

        # Already closed

        if (
            conversation.status
            ==
            "closed"
        ):

            return Response(
                {
                    "success": True,
                    "message": "Conversation already closed."
                }
            )

        # Close conversation

        conversation.status = "closed"

        conversation.unread_customer = 0

        conversation.unread_staff = 0

        conversation.save(
            update_fields=[
                "status",
                "unread_customer",
                "unread_staff",
            ]
        )

        return Response(
            {
                "success": True,
                "message": (
                    "Conversation closed successfully."
                )
            }
        )


class SaveGuestContactAPIView(
    APIView
):

    def post(
        self,
        request
    ):

        conversation_id = request.data.get(
            "conversation_id"
        )

        name = request.data.get(
            "name"
        )

        email = request.data.get(
            "email"
        )

        phone = request.data.get(
            "phone"
        )

        if not name:

            return Response(
                {
                    "success": False,
                    "message": "Name is required."
                },
                status=400
            )

        if not email:

            return Response(
                {
                    "success": False,
                    "message": "Email is required."
                },
                status=400
            )

        try:

            conversation = (
                Conversation.objects.get(
                    id=conversation_id
                )
            )

        except Conversation.DoesNotExist:

            return Response(
                {
                    "success": False,
                    "message": "Conversation not found."
                },
                status=404
            )

        conversation.guest_name = name
        conversation.guest_email = email
        conversation.guest_phone = phone
        conversation.contact_collected = True

        conversation.save(
            update_fields=[
                "guest_name",
                "guest_email",
                "guest_phone",
                "contact_collected",
            ]
        )

        return Response(
            {
                "success": True
            }
        )


#attachment
class UploadAttachmentAPIView(
    APIView
):

    def post(
        self,
        request
    ):

        try:

            conversation_id = (
                request.POST.get(
                    "conversation_id"
                )
            )

            file = request.FILES.get(
                "file"
            )

            if not file:

                return Response(
                    {
                        "success": False,
                        "message": "No file uploaded."
                    },
                    status=400
                )

            conversation = (
                Conversation.objects.get(
                    id=conversation_id
                )
            )

            if request.user.is_authenticated:

                message = Message.objects.create(
                    conversation=conversation,
                    sender=request.user,
                    body="[Attachment]"
                )

            else:

                message = Message.objects.create(
                    conversation=conversation,
                    guest_name=(
                        conversation.guest_name
                        or
                        "Guest"
                    ),
                    body="[Attachment]"
                )

            attachment = (
                Attachment.objects.create(
                    message=message,
                    file=file,
                    original_name=file.name,
                )
            )

            return Response(
                {
                    "success": True,
                    "attachment_id": attachment.id,
                }
            )

        except Exception as e:

            return Response(
                {
                    "success": False,
                    "message": str(e)
                },
                status=500
            )

# =========================================================
# FETCH MESSAGES
# =========================================================
class FetchMessagesAPIView(
    APIView
):

    authentication_classes = [
        SessionAuthentication
    ]

    permission_classes = [
        AllowAny
    ]

    def get(
        self,
        request,
        conversation_id
    ):

        try:

            conversation = (
                Conversation.objects.get(
                    id=conversation_id
                )
            )

        except Conversation.DoesNotExist:

            return Response(
                {
                    "success": False,
                    "message": "Conversation not found."
                },
                status=404
            )

        # =====================================
        # STAFF / ADMIN
        # =====================================

        if (
            request.user.is_authenticated
            and
            (
                request.user.is_staff
                or
                request.user.is_superuser
            )
        ):

            messages = (
                conversation.messages
                .select_related(
                    "sender"
                )
                .all()
            )

            return Response(
                {
                    "success": True,
                    "messages": (
                        MessageSerializer(
                            messages,
                            many=True,
                            context={
                                "request": request
                            }
                        ).data
                    )
                }
            )

        # =====================================
        # LOGGED-IN CUSTOMER
        # =====================================

        if (
            request.user.is_authenticated
            and
            conversation.customer
            and
            request.user == conversation.customer
        ):

            messages = (
                conversation.messages
                .select_related(
                    "sender"
                )
                .all()
            )

            return Response(
                {
                    "success": True,
                    "messages": (
                        MessageSerializer(
                            messages,
                            many=True,
                                context={ "request": request
                                }
                        ).data
                    )
                }
            )

        # =====================================
        # GUEST VISITOR
        # =====================================

        guest_token = request.session.get(
            "guest_chat_token"
        )

        if (
            conversation.guest_token
            != guest_token
        ):

            return Response(
                {
                    "success": False,
                    "message": "Access denied."
                },
                status=403
            )

        messages = (
            conversation.messages
            .select_related(
                "sender"
            )
            .all()
        )

        return Response(
            {
                "success": True,
                "messages": (
                    MessageSerializer(
                        messages,
                        many=True,
                            context={
                                "request": request}
                    ).data
                )
            }
        )