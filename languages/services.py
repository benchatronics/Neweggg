from functools import lru_cache

from transformers import MarianMTModel
from transformers import MarianTokenizer


@lru_cache(maxsize=20)
def load_translation_model(model_name):
    """
    Download each model only once and keep it in memory.
    """

    tokenizer = MarianTokenizer.from_pretrained(
        model_name
    )

    model = MarianMTModel.from_pretrained(
        model_name
    )

    return tokenizer, model


class LanguageTranslator:

    def translate(
        self,
        text,
        model_name,
    ):
        """
        Translate a single string.
        """

        if not text:
            return ""

        return self.translate_batch(
            [text],
            model_name,
        )[0]

    def translate_batch(
        self,
        texts,
        model_name,
        batch_size=32,
    ):
        """
        Translate many strings efficiently.
        """

        tokenizer, model = load_translation_model(
            model_name
        )

        translated = []

        for start in range(
            0,
            len(texts),
            batch_size,
        ):

            batch = texts[
                start:start + batch_size
            ]

            encoded = tokenizer(

                batch,

                return_tensors="pt",

                padding=True,

                truncation=True,

            )

            generated = model.generate(
                **encoded
            )

            translated.extend(

                tokenizer.batch_decode(

                    generated,

                    skip_special_tokens=True,

                )

            )

        return translated