from django.contrib import admin

from .models import (
    Conversation,
    Message,
    Attachment,
)


# =========================================================
# ATTACHMENT INLINE
# =========================================================

class AttachmentInline(
    admin.TabularInline
):

    model = Attachment

    extra = 0

    readonly_fields = [
        "file",
        "original_name",
        "uploaded_at",
    ]


# =========================================================
# MESSAGE INLINE
# =========================================================

class MessageInline(
    admin.TabularInline
):

    model = Message

    extra = 0

    show_change_link = True

    readonly_fields = [
        "sender",
        "guest_name",
        "body",
        "is_read",
        "created_at",
    ]

    can_delete = False


# =========================================================
# CONVERSATION
# =========================================================

@admin.register(Conversation)
class ConversationAdmin(
    admin.ModelAdmin
):

    list_display = [

        "id",

        "customer",

        "guest_name",

        "guest_email",

        "guest_phone",

        "assigned_staff",

        "status",

        "contact_collected",

        "unread_staff",

        "unread_customer",

        "last_message_at",

        "created_at",

    ]

    list_filter = [

        "status",

        "contact_collected",

        "created_at",

        "last_message_at",

    ]

    search_fields = [

        "id",

        "customer__username",

        "customer__email",

        "guest_name",

        "guest_email",

        "guest_phone",

    ]

    autocomplete_fields = [

        "customer",

        "assigned_staff",

    ]

    readonly_fields = [

        "guest_token",

        "last_message_at",

        "created_at",

    ]

    ordering = [

        "-last_message_at",

    ]

    inlines = [

        MessageInline,

    ]

    fieldsets = (

        (

            "Customer",

            {

                "fields": (

                    "customer",

                    "assigned_staff",

                )

            },

        ),

        (

            "Guest Information",

            {

                "fields": (

                    "guest_name",

                    "guest_email",

                    "guest_phone",

                    "guest_token",

                    "contact_collected",

                )

            },

        ),

        (

            "Conversation Status",

            {

                "fields": (

                    "status",

                    "unread_staff",

                    "unread_customer",

                    "last_message_at",

                    "created_at",

                )

            },

        ),

    )


# =========================================================
# MESSAGE
# =========================================================

@admin.register(Message)
class MessageAdmin(
    admin.ModelAdmin
):

    list_display = [

        "id",

        "conversation",

        "sender",

        "guest_name",

        "short_body",

        "is_read",

        "created_at",

    ]

    list_filter = [

        "is_read",

        "created_at",

    ]

    search_fields = [

        "body",

        "sender__username",

        "guest_name",

    ]

    autocomplete_fields = [

        "conversation",

        "sender",

    ]

    readonly_fields = [

        "created_at",

    ]

    ordering = [

        "-created_at",

    ]

    inlines = [

        AttachmentInline,

    ]

    def short_body(
        self,
        obj
    ):

        return obj.body[:80]

    short_body.short_description = (
        "Message"
    )


# =========================================================
# ATTACHMENT
# =========================================================

@admin.register(Attachment)
class AttachmentAdmin(
    admin.ModelAdmin
):

    list_display = [

        "id",

        "message",

        "original_name",

        "uploaded_at",

    ]

    search_fields = [

        "original_name",

    ]

    autocomplete_fields = [

        "message",

    ]

    readonly_fields = [

        "uploaded_at",

    ]

    ordering = [

        "-uploaded_at",

    ]