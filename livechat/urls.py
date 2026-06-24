from django.urls import path
from . import views

app_name = "livechat"

urlpatterns = [

    path(
        "",
        views.chat_home,
        name="home"
    ),

    path(
    "api/typing/",
    views.TypingStatusAPIView.as_view(),
    ),
    path(
    "api/typing/<int:conversation_id>/",
    views.TypingStateAPIView.as_view(),
),

    path(
    "api/status/",
    views.SupportStatusAPIView.as_view(),
    name="support_status"
),

    path(
    "api/reopen/",
    views.ReopenConversationAPIView.as_view(),
    name="reopen_conversation"
),

    path(
    "archive/",
    views.archived_conversations,
    name="archive"
),

    path(
    "test-email/",
    views.test_email,
),

    path(
    "api/upload/",
    views.UploadAttachmentAPIView.as_view(),
    name="upload_attachment",
),

    path(
    "api/save-contact/",
    views.SaveGuestContactAPIView.as_view(),
    name="save_guest_contact",
),

    path(
    "staff/",
    views.staff_inbox,
    name="staff_inbox",
),


    path(
    "api/close/",
    views.CloseConversationAPIView.as_view(),
    name="close_conversation",
),

    path(
    "api/send/",
    views.SendMessageAPIView.as_view(),
    name="send_message",
),
    path(
    "api/messages/<int:conversation_id>/",
    views.FetchMessagesAPIView.as_view(),
    name="fetch_messages",
),

    path(
    "staff/<int:conversation_id>/",
    views.staff_conversation,
    name="staff_conversation",
),


]