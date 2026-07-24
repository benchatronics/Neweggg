from .services import LanguageTranslator


translator = LanguageTranslator()


def translate_text(
    text,
    language,
):

    if not text:
        return ""

    if language.code == "en":
        return text

    if not language.model_name:
        return text

    return translator.translate(

        text,

        language.model_name,

    )


def translate_batch(
    texts,
    language,
):

    if not texts:
        return []

    if language.code == "en":
        return texts

    if not language.model_name:
        return texts

    return translator.translate_batch(

        texts,

        language.model_name,

    )