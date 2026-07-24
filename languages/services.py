from functools import lru_cache

import torch
from transformers import MarianMTModel
from transformers import MarianTokenizer


DEVICE = torch.device(
    "cuda"
    if torch.cuda.is_available()
    else "cpu"
)


@lru_cache(maxsize=20)
def load_translation_model(model_name):
    """
    Load and cache a MarianMT model.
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

    Features
    --------
    - Models cached in memory.
    - Automatic GPU support.
    - CPU friendly.
    - Fast greedy decoding.
    """

    def translate(
        self,
        text,
        model_name,
    ):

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
        batch_size=16,
    ):
        """
        Translate many texts efficiently.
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

            batch = [

                text

                for text in texts[
                    start:start + batch_size
                ]

                if text

            ]

            if not batch:
                continue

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

                **encoded,

                max_new_tokens=256,

                num_beams=1,

                do_sample=False,

                early_stopping=True,

                use_cache=True,

            )

            translated.extend(

                tokenizer.batch_decode(

                    generated,

                    skip_special_tokens=True,

                    clean_up_tokenization_spaces=True,

                )

            )

            if DEVICE.type == "cuda":

                torch.cuda.empty_cache()

        return translated