from django import forms

from accounts.models import CustomerAddress


class CustomerAddressForm(forms.ModelForm):

    class Meta:

        model = CustomerAddress

        fields = [

            "full_name",

            "phone",

            "country",

            "state",

            "city",

            "address_line_1",

            "address_line_2",

            "postal_code",

        ]