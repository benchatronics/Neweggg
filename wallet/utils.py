# wallet/utils.py

from decimal import Decimal

from wallet.models import FiatRate


CURRENCY_SYMBOLS = {
    "USD": "$",
    "EUR": "€",
    "GBP": "£",
}

CURRENCY_NAMES = {
    "USD": "US Dollar",
    "EUR": "Euro",
    "GBP": "British Pound",
}

# =========================================================
# GET FIAT RATE
# =========================================================

def get_fiat_rate(currency):

    # =============================================
    # USD BASE
    # =============================================

    if currency == 'USD':

        return Decimal('1.00')

    # =============================================
    # DATABASE RATE
    # =============================================

    rate = FiatRate.objects.filter(
        currency=currency
    ).first()

    # =============================================
    # FALLBACK
    # =============================================

    if not rate:

        return Decimal('1.00')

    return Decimal(rate.usd_rate)


# =========================================================
# USD TO EUR
# =========================================================

def convert_usd_to_eur(amount):

    eur_rate = get_fiat_rate('EUR')

    return (
        Decimal(amount)
        /
        eur_rate
    )


# =========================================================
# USD TO GBP
# =========================================================

def convert_usd_to_gbp(amount):

    gbp_rate = get_fiat_rate('GBP')

    return (
        Decimal(amount)
        /
        gbp_rate
    )


# =========================================================
# CONVERT TO USD
# Example:
# €100 -> $108
# =========================================================

def convert_to_usd(
    amount,
    currency
):

    rate = get_fiat_rate(currency)

    return (
        Decimal(amount)
        *
        rate
    )


# =========================================================
# CONVERT FROM USD
# Example:
# $108 -> €100
# =========================================================

def convert_from_usd(
    amount_usd,
    currency
):

    amount_usd = Decimal(amount_usd)

    # =============================================
    # USD BASE
    # =============================================

    if currency == 'USD':

        return amount_usd

    rate = get_fiat_rate(currency)

    # =============================================
    # SAFETY
    # =============================================

    if rate <= 0:

        return amount_usd

    return (
        amount_usd
        /
        rate
    )