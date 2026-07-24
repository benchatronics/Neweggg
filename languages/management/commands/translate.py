import time

from django.core.management.base import BaseCommand

from languages.config import TRANSLATABLE_MODELS
from languages.models import Language
from languages.translation_manager import TranslationManager


class Command(BaseCommand):

    help = "Translate all configured models."

    def add_arguments(self, parser):

        parser.add_argument(
            "--force",
            action="store_true",
            help="Re-translate existing translations.",
        )

        parser.add_argument(
            "--model",
            type=str,
            help="Translate only one model (example: WarehouseProduct).",
        )

        parser.add_argument(
            "--language",
            type=str,
            help="Translate only one language (example: fr).",
        )

    def handle(self, *args, **options):

        started = time.time()

        manager = TranslationManager()

        force = options["force"]

        model_filter = options.get("model")

        language_filter = options.get("language")

        if language_filter:

            languages = Language.objects.filter(
                code=language_filter,
                is_active=True,
            )

            if not languages.exists():

                self.stdout.write(
                    self.style.ERROR(
                        f"Language '{language_filter}' not found."
                    )
                )

                return

            manager.languages = languages

        configs = TRANSLATABLE_MODELS

        if model_filter:

            configs = [

                config

                for config in configs

                if config["model"].__name__ == model_filter

            ]

            if not configs:

                self.stdout.write(
                    self.style.ERROR(
                        f"Model '{model_filter}' is not configured."
                    )
                )

                return

        total_models = len(configs)

        self.stdout.write("")
        self.stdout.write("=" * 70)
        self.stdout.write("Starting Translation")
        self.stdout.write("=" * 70)

        self.stdout.write(
            f"Models : {total_models}"
        )

        self.stdout.write(
            f"Force  : {'Yes' if force else 'No'}"
        )

        if language_filter:

            self.stdout.write(
                f"Language : {language_filter}"
            )

        for index, config in enumerate(
            configs,
            start=1,
        ):

            model = config["model"]

            fields = config["fields"]

            queryset = model.objects.all()

            count = queryset.count()

            self.stdout.write("")
            self.stdout.write("-" * 70)

            self.stdout.write(
                f"[{index}/{total_models}] {model.__name__}"
            )

            self.stdout.write(
                f"Fields  : {', '.join(fields)}"
            )

            self.stdout.write(
                f"Records : {count}"
            )

            if count == 0:

                self.stdout.write(
                    self.style.WARNING(
                        "No records found."
                    )
                )

                continue

            model_start = time.time()

            try:

                manager.translate_queryset(
                    queryset=queryset,
                    fields=fields,
                    force=force,
                )

            except Exception as exc:

                self.stdout.write(
                    self.style.ERROR(
                        f"Failed: {exc}"
                    )
                )

                continue

            elapsed = round(
                time.time() - model_start,
                2,
            )

            self.stdout.write(
                self.style.SUCCESS(
                    f"{model.__name__} completed in {elapsed} seconds."
                )
            )

        total_elapsed = round(
            time.time() - started,
            2,
        )

        self.stdout.write("")
        self.stdout.write("=" * 70)

        self.stdout.write(
            self.style.SUCCESS(
                "Translation finished successfully."
            )
        )

        self.stdout.write(
            self.style.SUCCESS(
                f"Total time: {total_elapsed} seconds."
            )
        )

        self.stdout.write("=" * 70)