from django.contrib.contenttypes.models import ContentType
from django.db import transaction
from django.utils import timezone

from .models import Language
from .models import Translation
from .utils import translate_batch


class TranslationManager:
    """
    Universal translation engine for any configured model.
    """

    def __init__(self):
        self.languages = Language.objects.filter(
            is_active=True
        ).exclude(
            is_default=True
        )

    @transaction.atomic
    def translate_instance(
        self,
        instance,
        fields,
        force=False,
    ):
        """
        Translate a single model instance.
        """

        self.translate_queryset(
            queryset=instance.__class__.objects.filter(
                pk=instance.pk
            ),
            fields=fields,
            force=force,
        )

    @transaction.atomic
    def translate_queryset(
        self,
        queryset,
        fields,
        force=False,
        chunk_size=200,
    ):
        """
        Translate a queryset using batch translation.

        - Processes records in chunks.
        - Translates one field for many objects at once.
        - Much faster than translating one object at a time.
        """

        model = queryset.model
        content_type = ContentType.objects.get_for_model(model)

        total = queryset.count()

        if total == 0:
            return

        processed = 0

        while True:

            chunk = list(
                queryset[
                    processed:processed + chunk_size
                ]
            )

            if not chunk:
                break

            for language in self.languages:

                for field_name in fields:

                    objects = []
                    texts = []

                    for obj in chunk:

                        text = getattr(
                            obj,
                            field_name,
                            "",
                        )

                        if not text:
                            continue

                        objects.append(obj)
                        texts.append(text)

                    if not texts:
                        continue

                    try:

                        translated_texts = translate_batch(
                            texts,
                            language,
                        )

                    except Exception as exc:

                        for obj in objects:

                            translation, _ = (
                                Translation.objects.get_or_create(
                                    content_type=content_type,
                                    object_id=obj.pk,
                                    language=language,
                                    field_name=field_name,
                                    defaults={
                                        "status": Translation.STATUS_PENDING,
                                    },
                                )
                            )

                            translation.status = (
                                Translation.STATUS_FAILED
                            )

                            translation.error_message = str(exc)

                            translation.save(
                                update_fields=[
                                    "status",
                                    "error_message",
                                    "updated_at",
                                ]
                            )

                        continue

                    for obj, translated_text in zip(
                        objects,
                        translated_texts,
                    ):

                        translation, _ = (
                            Translation.objects.get_or_create(
                                content_type=content_type,
                                object_id=obj.pk,
                                language=language,
                                field_name=field_name,
                                defaults={
                                    "status": Translation.STATUS_PENDING,
                                },
                            )
                        )

                        if (
                            not force
                            and translation.status
                            == Translation.STATUS_TRANSLATED
                        ):
                            continue

                        translation.translated_text = translated_text

                        translation.status = (
                            Translation.STATUS_TRANSLATED
                        )

                        translation.error_message = ""

                        translation.translated_at = (
                            timezone.now()
                        )

                        translation.save(
                            update_fields=[
                                "translated_text",
                                "status",
                                "error_message",
                                "translated_at",
                                "updated_at",
                            ]
                        )

            processed += len(chunk)

            print(
                f"Translated {processed}/{total} {model.__name__} records."
            )