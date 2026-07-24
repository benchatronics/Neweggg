from django.test import TestCase

from .models import Language
from .utils import translate_text


class TranslationTest(TestCase):

    def test_french_translation(self):

        language = Language.objects.create(

            name="French",

            code="fr",

            model_name="Helsinki-NLP/opus-mt-en-fr",

        )

        result = translate_text(

            "Welcome to Negofficial",

            language,

        )

        print(result)

        self.assertTrue(result)