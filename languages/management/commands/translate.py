from django.core.management.base import BaseCommand

from languages.config import TRANSLATABLE_MODELS
from languages.translation_manager import TranslationManager


class Command(BaseCommand):

    help = "Translate all configured models."

    def add_arguments(self, parser):

        parser.add_argument(
            "--force",
            action="store_true",
            help="Re-translate existing translations.",
        )

    def handle(self, *args, **options):

        manager = TranslationManager()

        force = options["force"]

        total_models = len(
            TRANSLATABLE_MODELS
        )

        self.stdout.write("")
        self.stdout.write("=" * 60)
        self.stdout.write("Starting Translation")
        self.stdout.write("=" * 60)

        for index, config in enumerate(
            TRANSLATABLE_MODELS,
            start=1,
        ):

            model = config["model"]

            fields = config["fields"]

            queryset = model.objects.all()

            count = queryset.count()

            self.stdout.write("")
            self.stdout.write(
                f"[{index}/{total_models}] "
                f"{model.__name__}"
            )

            self.stdout.write(
                f"Records: {count}"
            )

            if count == 0:

                self.stdout.write(
                    self.style.WARNING(
                        "No records found."
                    )
                )

                continue

            manager.translate_queryset(
                queryset=queryset,
                fields=fields,
                force=force,
            )

            self.stdout.write(
                self.style.SUCCESS(
                    f"{model.__name__} completed."
                )
            )

        self.stdout.write("")
        self.stdout.write(
            self.style.SUCCESS(
                "=" * 60
            )
        )

        self.stdout.write(
            self.style.SUCCESS(
                "Translation finished successfully."
            )
        )

        self.stdout.write(
            self.style.SUCCESS(
                "=" * 60
            )
        )