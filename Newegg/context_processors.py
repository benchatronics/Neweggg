from django.conf import settings
from django.utils.translation import get_language

def language_context(request):

    current = get_language()

    return {
        "CURRENT_LANGUAGE": current,
        "LANGUAGE_CONFIG": settings.LANGUAGE_CONFIG,
    }