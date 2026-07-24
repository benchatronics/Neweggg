from functools import lru_cache

import torch
from transformers import MarianMTModel
from transformers import MarianTokenizer


DEVICE = torch.device(
    "cuda" if torch.cuda.is_available() else "cpu"
)


@lru_cache(maxsize=20)
def load_translation_model(model_name):
    """
    Load a MarianMT model once and keep it in memory.
    """

    tokenizer = MarianTokenizer.from_pretrained(
        model_name
    )

    model = MarianMTModel.from_pretrained(
        model_name
    )

    model.to(DEVICE)

    model.eval()

    return tokenizer, model


class LanguageTranslator:
    """
    High-performance MarianMT translator.

    - Models are cached.
    - Uses GPU automatically when available.
    - Runs in inference mode.
    - Batch translates efficiently.
    """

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

    @torch.inference_mode()
    def translate_batch(
        self,
        texts,
        model_name,
        batch_size=64,
    ):
        """
        Translate multiple strings efficiently.
        """

        if not texts:
            return []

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
                max_length=512,
            )

            encoded = {
                key: value.to(DEVICE)
                for key, value in encoded.items()
            }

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