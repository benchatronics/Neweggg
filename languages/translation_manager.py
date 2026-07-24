from django.contrib.contenttypes.models import ContentType
from django.db import transaction
from django.utils import timezone

from .models import Language
from .models import Translation
from .utils import translate_batch


class TranslationManager:
    """
    Universal translation engine.

    Features
    --------
    - Bulk create/update
    - Batch translation
    - Skip already translated text
    - Automatically retranslate if source text changes
    - Minimal database queries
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
        chunk_size=500,
    ):

        model = queryset.model

        content_type = ContentType.objects.get_for_model(
            model
        )

        total = queryset.count()

        if total == 0:
            return

        processed = 0

        while processed < total:

            chunk = list(
                queryset[
                    processed:processed + chunk_size
                ]
            )

            if not chunk:
                break

            object_ids = [
                obj.pk
                for obj in chunk
            ]

            now = timezone.now()

            for language in self.languages:

                existing = Translation.objects.filter(
                    content_type=content_type,
                    language=language,
                    object_id__in=object_ids,
                    field_name__in=fields,
                )

                existing_map = {

                    (
                        t.object_id,
                        t.field_name,
                    ): t

                    for t in existing

                }

                for field_name in fields:

                    objects = []
                    texts = []

                    for obj in chunk:

                        source_text = (
                            getattr(
                                obj,
                                field_name,
                                "",
                            )
                            or ""
                        ).strip()

                        if not source_text:
                            continue

                        key = (
                            obj.pk,
                            field_name,
                        )

                        translation = existing_map.get(
                            key
                        )

                        if (
                            not force
                            and translation
                            and not translation.needs_retranslation(
                                source_text
                            )
                        ):
                            continue

                        objects.append(obj)
                        texts.append(source_text)

                    if not texts:
                        continue

                    try:

                        translated = translate_batch(
                            texts,
                            language,
                        )

                    except Exception as exc:

                        failed = []

                        for obj in objects:

                            source_text = (
                                getattr(
                                    obj,
                                    field_name,
                                    "",
                                )
                                or ""
                            ).strip()

                            key = (
                                obj.pk,
                                field_name,
                            )

                            translation = existing_map.get(
                                key
                            )

                            if translation is None:

                                translation = Translation(
                                    content_type=content_type,
                                    object_id=obj.pk,
                                    language=language,
                                    field_name=field_name,
                                    source_text=source_text,
                                )

                            else:

                                translation.source_text = source_text

                            translation.status = (
                                Translation.STATUS_FAILED
                            )

                            translation.error_message = str(
                                exc
                            )

                            failed.append(
                                translation
                            )

                        new_failed = [
                            t
                            for t in failed
                            if t.pk is None
                        ]

                        existing_failed = [
                            t
                            for t in failed
                            if t.pk
                        ]

                        if new_failed:

                            Translation.objects.bulk_create(
                                new_failed,
                                batch_size=500,
                            )

                        if existing_failed:

                            Translation.objects.bulk_update(
                                existing_failed,
                                [
                                    "source_text",
                                    "status",
                                    "error_message",
                                ],
                                batch_size=500,
                            )

                        continue

                    creates = []

                    updates = []

                    for obj, translated_text in zip(
                        objects,
                        translated,
                    ):

                        source_text = (
                            getattr(
                                obj,
                                field_name,
                                "",
                            )
                            or ""
                        ).strip()

                        key = (
                            obj.pk,
                            field_name,
                        )

                        translation = existing_map.get(
                            key
                        )

                        if translation is None:

                            creates.append(

                                Translation(

                                    content_type=content_type,

                                    object_id=obj.pk,

                                    language=language,

                                    field_name=field_name,

                                    source_text=source_text,

                                    translated_text=translated_text,

                                    status=Translation.STATUS_TRANSLATED,

                                    translated_at=now,

                                    error_message="",

                                )

                            )

                        else:

                            translation.source_text = (
                                source_text
                            )

                            translation.translated_text = (
                                translated_text
                            )

                            translation.status = (
                                Translation.STATUS_TRANSLATED
                            )

                            translation.error_message = ""

                            translation.translated_at = now

                            updates.append(
                                translation
                            )

                    if creates:

                        Translation.objects.bulk_create(
                            creates,
                            batch_size=500,
                        )

                    if updates:

                        Translation.objects.bulk_update(
                            updates,
                            [
                                "source_text",
                                "translated_text",
                                "status",
                                "error_message",
                                "translated_at",
                            ],
                            batch_size=500,
                        )

            processed += len(chunk)

            print(
                f"Translated {processed}/{total} {model.__name__} records."
            )