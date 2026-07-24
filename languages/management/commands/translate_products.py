from django.core.management.base import BaseCommand
from django.contrib.contenttypes.models import ContentType
from django.utils import timezone

from newegg_app.models import WarehouseProduct

from languages.models import Language
from languages.models import Translation
from languages.utils import translate_text


class Command(BaseCommand):

    help = "Translate Warehouse Products"

    def handle(self, *args, **options):

        languages = Language.objects.filter(
            is_active=True
        ).exclude(
            is_default=True
        )

        products = WarehouseProduct.objects.all()

        total = products.count()

        self.stdout.write(
            self.style.SUCCESS(
                f"Found {total} products."
            )
        )

        for product in products:

            self.stdout.write(
                f"Translating: {product.name}"
            )

            for language in languages:

                fields = [

                    "name",

                    "description",

                ]

                for field in fields:

                    value = getattr(
                        product,
                        field,
                        "",
                    )

                    if not value:

                        continue

                    try:

                        translated = translate_text(

                            value,

                            language,

                        )

                        Translation.objects.update_or_create(

                            content_type=ContentType.objects.get_for_model(product),

                            object_id=product.pk,

                            language=language,

                            field_name=field,

                            defaults={

                                "translated_text": translated,

                                "status": Translation.STATUS_TRANSLATED,

                                "translated_at": timezone.now(),

                                "error_message": "",

                            },

                        )

                    except Exception as e:

                        Translation.objects.update_or_create(

                            content_type=ContentType.objects.get_for_model(product),

                            object_id=product.pk,

                            language=language,

                            field_name=field,

                            defaults={

                                "translated_text": "",

                                "status": Translation.STATUS_FAILED,

                                "error_message": str(e),

                            },

                        )

                        self.stdout.write(

                            self.style.ERROR(

                                str(e)

                            )

                        )

        self.stdout.write(

            self.style.SUCCESS(

                "Translation completed."

            )

        )