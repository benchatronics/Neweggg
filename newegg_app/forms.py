from django import forms

from django.contrib import admin, messages
from django.core.exceptions import ValidationError
from parler.admin import TranslatableAdmin


from .models import WarehouseCategory

from .models import WarehouseProduct


from django import forms
from django.core.exceptions import ValidationError

from parler.forms import TranslatableModelForm

from .models import WarehouseCategory


class WarehouseCategoryAdminForm(TranslatableModelForm):

    class Meta:

        model = WarehouseCategory

        fields = "__all__"

    def clean(self):

        cleaned_data = super().clean()

        language = self.language_code

        if language != "en":

            try:

                english = self.instance.get_translation("en")

                if not english.name.strip():

                    raise ValidationError(
                        "Please create the English translation before adding other languages."
                    )

            except Exception:

                raise ValidationError(
                    "Please create the English translation before adding other languages."
                )

        return cleaned_data

from django.core.exceptions import ValidationError

from parler.forms import TranslatableModelForm

from .models import WarehouseProduct


from django import forms
from django.core.exceptions import ValidationError

from parler.forms import TranslatableModelForm

from .models import WarehouseProduct


class WarehouseProductAdminForm(TranslatableModelForm):

    class Meta:
        model = WarehouseProduct
        exclude = ()

    def clean(self):

        cleaned_data = super().clean()

        language = self.language_code

        if language != "en":

            try:

                english = self.instance.get_translation("en")

                if not english.name.strip():

                    self.add_error(
                        "name",
                        "Please create the English translation before adding other languages.",
                    )

            except Exception:

                self.add_error(
                    "name",
                    "Please create the English translation before adding other languages.",
                )

        return cleaned_data


"""
class WarehouseProductAdminForm(forms.ModelForm):

    class Meta:
        model = WarehouseProduct
        fields = "__all__"

    def clean(self):

        cleaned_data = super().clean()

        language = getattr(
            self.instance,
            "_current_language",
            None,
        )

        if language != "en":

            try:

                english = self.instance.get_translation(
                    "en"
                )

                if not english.name.strip():

                    raise ValidationError(
                        "Please create the English translation before adding other languages."
                    )

            except Exception:

                raise ValidationError(
                    "Please create the English translation before adding other languages."
                )

        return cleaned_data
"""

