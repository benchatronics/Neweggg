from django.contrib import admin

from .models import Language
from .models import Translation


@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):

    list_display = (

        "name",

        "code",

        "is_default",

        "is_active",

    )

    search_fields = (

        "name",

        "code",

    )


@admin.register(Translation)
class TranslationAdmin(admin.ModelAdmin):

    list_display = (

        "content_type",

        "object_id",

        "field_name",

        "language",

        "is_auto_translated",

    )

    list_filter = (

        "language",

        "content_type",

    )

    search_fields = (

        "translated_text",

    )