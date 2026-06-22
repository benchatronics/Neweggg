from decimal import Decimal

from django import forms

from wallet.models import (
    CryptoWallet,
    Transaction,
)


# =========================================================
# CREATE WITHDRAWAL FORM
# =========================================================

class WithdrawalForm(forms.Form):

    DISPLAY_CURRENCIES = (
        ('USD', 'USD'),
        ('EUR', 'EUR'),
        ('GBP', 'GBP'),
    )

    amount = forms.DecimalField(
        max_digits=20,
        decimal_places=2,
        min_value=Decimal('1.00'),

        widget=forms.NumberInput(
            attrs={
                'placeholder': 'Enter amount',
                'class': 'wallet-input',
            }
        )
    )

    crypto_type = forms.ChoiceField(
        choices=Transaction.CRYPTO_CHOICES,

        widget=forms.HiddenInput()
    )

    wallet_address = forms.CharField(
        max_length=255,

        widget=forms.TextInput(
            attrs={
                'placeholder': 'Enter wallet address',
                'class': 'wallet-input',
            }
        )
    )

    display_currency = forms.ChoiceField(
        choices=DISPLAY_CURRENCIES,

        widget=forms.HiddenInput()
    )

    pin = forms.CharField(
        max_length=6,

        widget=forms.PasswordInput(
            attrs={
                'placeholder': 'Enter withdrawal PIN',
                'class': 'wallet-input',
            }
        )
    )

    # =====================================================
    # VALIDATE WALLET ADDRESS
    # =====================================================

    def clean_wallet_address(self):

        wallet_address = (
            self.cleaned_data['wallet_address']
            .strip()
        )

        if len(wallet_address) < 20:

            raise forms.ValidationError(
                'Invalid wallet address.'
            )

        return wallet_address

    # =====================================================
    # VALIDATE CRYPTO TYPE
    # =====================================================

    def clean_crypto_type(self):

        crypto_type = self.cleaned_data[
            'crypto_type'
        ]

        exists = CryptoWallet.objects.filter(
            crypto=crypto_type,
            is_active=True
        ).exists()

        if not exists:

            raise forms.ValidationError(
                'Selected crypto unavailable.'
            )

        return crypto_type

# =========================================================
# SET WITHDRAWAL PIN FORM
# =========================================================

class SetWithdrawalPINForm(forms.Form):

    pin = forms.CharField(
        max_length=6,
        min_length=4,
        widget=forms.PasswordInput(
            attrs={
                'placeholder': 'Enter PIN'
            }
        )
    )

    confirm_pin = forms.CharField(
        max_length=6,
        min_length=4,
        widget=forms.PasswordInput(
            attrs={
                'placeholder': 'Confirm PIN'
            }
        )
    )

    def clean(self):

        cleaned_data = super().clean()

        pin = cleaned_data.get('pin')

        confirm_pin = cleaned_data.get(
            'confirm_pin'
        )

        if pin != confirm_pin:

            raise forms.ValidationError(
                'PINs do not match.'
            )

        if not pin.isdigit():

            raise forms.ValidationError(
                'PIN must contain numbers only.'
            )

        return cleaned_data



# =========================================================
# CREATE DEPOSIT FORM
# =========================================================

class DepositForm(forms.Form):

    DISPLAY_CURRENCIES = (
        ('USD', 'USD'),
        ('EUR', 'EUR'),
        ('GBP', 'GBP'),
    )

    amount = forms.DecimalField(
        max_digits=20,
        decimal_places=2,
        min_value=1
    )

    crypto_type = forms.ChoiceField(
        choices=Transaction.CRYPTO_CHOICES
    )

    display_currency = forms.ChoiceField(
        choices=DISPLAY_CURRENCIES
    )