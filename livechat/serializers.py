from rest_framework import serializers

from .models import (
    Message,
    Attachment
)


class AttachmentSerializer(
    serializers.ModelSerializer
):

    file_url = serializers.SerializerMethodField()

    class Meta:

        model = Attachment

        fields = [
            "id",
            "file_url",
            "original_name",
        ]

    def get_file_url(
        self,
        obj
    ):

        if obj.file:

            return obj.file.url

        return None


class MessageSerializer(
    serializers.ModelSerializer
):

    sender_name = serializers.SerializerMethodField()

    is_mine = serializers.SerializerMethodField()

    attachments = (
        AttachmentSerializer(
            many=True,
            read_only=True
        )
    )

    class Meta:

        model = Message

        fields = [

            "id",

            "body",

            "sender_name",

            "is_mine",

            "attachments",

            "is_read",

            "created_at",

        ]

    def get_sender_name(
        self,
        obj
    ):

        if obj.sender:

            full_name = (
                obj.sender.get_full_name()
            )

            if full_name:

                return full_name

            return (
                obj.sender.username
            )

        if obj.guest_name:

            return obj.guest_name

        return "Guest"

    def get_is_mine(
        self,
        obj
    ):

        request = self.context.get(
            "request"
        )

        if not request:

            return False

        # Logged in user
        if request.user.is_authenticated:

            return (
                obj.sender
                ==
                request.user
            )

        # Guest user
        guest_token = (
            request.session.get(
                "guest_chat_token"
            )
        )

        return (
            obj.conversation.guest_token
            ==
            guest_token
            and
            not obj.sender
        )