from .services import LanguageTranslator


translator = LanguageTranslator()


def translate_text(
    text,
    language,
):
    """
    Translate a single string.
    """

    if not text:
        return ""

    text = str(text).strip()

    if not text:
        return ""

    if (
        language is None
        or language.code == "en"
        or not language.model_name
    ):
        return text

    return translator.translate(
        text,
        language.model_name,
    )


def translate_batch(
    texts,
    language,
):
    """
    Translate multiple strings.
    """

    if not texts:
        return []

    cleaned = [
        str(text).strip()
        if text else ""
        for text in texts
    ]

    if (
        language is None
        or language.code == "en"
        or not language.model_name
    ):
        return cleaned

    if not any(cleaned):
        return cleaned

    return translator.translate_batch(
        cleaned,
        language.model_name,
    )