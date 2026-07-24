from django import template
from django.contrib.contenttypes.models import ContentType

from languages.models import Language, Translation

register = template.Library()


def _get_request_cache(request):
    """
    Creates a per-request cache.

    The cache lives only for the lifetime of the request.
    """
    if not hasattr(request, "_translation_cache"):
        request._translation_cache = {
            "languages": {},
            "content_types": {},
            "translations": {},
        }
    return request._translation_cache


@register.simple_tag(takes_context=True)
def translate(context, instance, field_name):
    """
    Usage:

        {% load language_tags %}

        {% translate product "name" %}
        {% translate product "description" %}
        {% translate category "name" %}
        {% translate store "name" %}

    Falls back to the original value if:
        - language is English
        - translation doesn't exist
        - translation failed
        - object is None
        - field doesn't exist
    """

    if instance is None:
        return ""

    request = context.get("request")

    if request is None:
        return getattr(instance, field_name, "")

    language_code = getattr(request, "LANGUAGE_CODE", "en")

    # English always uses original text
    if language_code == "en":
        return getattr(instance, field_name, "")

    cache = _get_request_cache(request)

    # --------------------------------------------------
    # Language Cache
    # --------------------------------------------------

    language = cache["languages"].get(language_code)

    if language is None:

        language = (
            Language.objects.filter(
                code=language_code,
                is_active=True,
            )
            .only("id")
            .first()
        )

        cache["languages"][language_code] = language

    if language is None:
        return getattr(instance, field_name, "")

    # --------------------------------------------------
    # ContentType Cache
    # --------------------------------------------------

    model = instance.__class__

    content_type = cache["content_types"].get(model)

    if content_type is None:

        content_type = ContentType.objects.get_for_model(model)

        cache["content_types"][model] = content_type

    # --------------------------------------------------
    # Translation Cache
    # --------------------------------------------------

    cache_key = (
        content_type.pk,
        instance.pk,
        language.pk,
        field_name,
    )

    if cache_key in cache["translations"]:

        translated = cache["translations"][cache_key]

    else:

        translated = (
            Translation.objects.filter(
                content_type=content_type,
                object_id=instance.pk,
                language=language,
                field_name=field_name,
                status="translated",
            )
            .values_list(
                "translated_text",
                flat=True,
            )
            .first()
        )

        cache["translations"][cache_key] = translated

    if translated:
        return translated

    return getattr(instance, field_name, "")