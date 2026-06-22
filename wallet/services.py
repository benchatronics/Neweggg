# =========================================================
# wallet/services.py
# =========================================================

from decimal import Decimal

from django.db import transaction
from django.utils import timezone

from wallet.models import (
    CryptoWallet,
    Deposit,
    ExchangeRate,
    Transaction,
    Withdrawal,
)


# =========================================================
# CREATE DEPOSIT
# =========================================================

@transaction.atomic
def create_deposit(
    *,
    user,
    display_amount,
    amount_usd,
    crypto_type,
    wallet_address,
    display_currency='USD',
):

    amount_usd = Decimal(amount_usd)

    display_amount = Decimal(display_amount)

    # =====================================================
    # EXCHANGE RATE
    # =====================================================

    rate = ExchangeRate.objects.filter(
        crypto=crypto_type
    ).first()

    if not rate:

        raise Exception(
            f'No exchange rate found for {crypto_type}.'
        )

    # =====================================================
    # ADMIN CRYPTO WALLET
    # =====================================================

    crypto_wallet = CryptoWallet.objects.filter(
        crypto=crypto_type,
        is_active=True
    ).first()

    if not crypto_wallet:

        raise Exception(
            f'{crypto_type} wallet unavailable.'
        )

    # =====================================================
    # CALCULATE CRYPTO AMOUNT
    # =====================================================

    crypto_amount = (
        amount_usd /
        Decimal(rate.usd_rate)
    ).quantize(
        Decimal('0.00000001')
    )

    # =====================================================
    # CREATE TRANSACTION
    # =====================================================

    transaction_obj = Transaction.objects.create(

        user=user,

        transaction_type='deposit',

        status='pending',

        crypto_type=crypto_type,

        # =============================================
        # DISPLAY
        # =============================================

        display_currency=display_currency,

        display_amount=display_amount,

        # =============================================
        # INTERNAL USD LEDGER
        # =============================================

        amount_usd=amount_usd,

        # =============================================
        # CRYPTO
        # =============================================

        crypto_amount=crypto_amount,

        exchange_rate=rate.usd_rate,

        wallet_address=crypto_wallet.wallet_address,

        ip_address=None,

        device_info=None,
    )

    # =====================================================
    # CREATE DEPOSIT
    # =====================================================

    deposit = Deposit.objects.create(

        user=user,

        transaction=transaction_obj,

        deposit_wallet=crypto_wallet,
    )

    return deposit


# =========================================================
# CREATE WITHDRAWAL
# =========================================================

@transaction.atomic
def create_withdrawal(
    *,
    user,
    display_amount,
    amount_usd,
    crypto_type,
    wallet_address,
    pin,
    display_currency='USD',
):

    from wallet.models import Wallet

    # =====================================================
    # LOCK WALLET ROW
    # PREVENT DOUBLE WITHDRAWAL RACE CONDITIONS
    # =====================================================

    wallet = (
        Wallet.objects
        .select_for_update()
        .get(user=user)
    )

    profile = user.customer_profile

    amount_usd = Decimal(amount_usd)

    display_amount = Decimal(display_amount)

    # =====================================================
    # ACCOUNT CHECKS
    # =====================================================

    if not wallet.is_active:

        raise Exception(
            'Wallet disabled.'
        )

    if profile.withdrawals_locked:

        raise Exception(
            'Withdrawals disabled.'
        )

    if profile.account_status != 'active':

        raise Exception(
            'Account restricted.'
        )

    # =====================================================
    # VALIDATE WALLET ADDRESS
    # =====================================================

    wallet_address = wallet_address.strip()

    if len(wallet_address) < 20:

        raise Exception(
            'Invalid wallet address.'
        )

    # =====================================================
    # ACTIVE CRYPTO WALLET
    # =====================================================

    crypto_wallet = CryptoWallet.objects.filter(
        crypto=crypto_type,
        is_active=True
    ).first()

    if not crypto_wallet:

        raise Exception(
            f'{crypto_type} withdrawal unavailable.'
        )

    # =====================================================
    # MINIMUM WITHDRAWAL CHECK
    # =====================================================

    if amount_usd < crypto_wallet.minimum_withdrawal:

        raise Exception(
            f'Minimum withdrawal is '
            f'${crypto_wallet.minimum_withdrawal}'
        )

    # =====================================================
    # AVAILABLE BALANCE CHECK
    # =====================================================

    if wallet.available_balance < amount_usd:

        raise Exception(
            'Insufficient balance.'
        )

    # =====================================================
    # PIN CHECK
    # =====================================================

    if not hasattr(user, 'withdrawal_pin'):

        raise Exception(
            'Withdrawal PIN not configured.'
        )

    withdrawal_pin = user.withdrawal_pin

    valid_pin = withdrawal_pin.verify_pin(pin)

    if not valid_pin:

        raise Exception(
            'Invalid withdrawal PIN.'
        )

    # =====================================================
    # EXCHANGE RATE
    # =====================================================

    rate = ExchangeRate.objects.filter(
        crypto=crypto_type
    ).first()

    if not rate:

        raise Exception(
            f'No exchange rate found for {crypto_type}.'
        )

    # =====================================================
    # CALCULATE CRYPTO AMOUNT
    # =====================================================

    crypto_amount = (
        amount_usd /
        Decimal(rate.usd_rate)
    ).quantize(
        Decimal('0.00000001')
    )

    # =====================================================
    # LOCK USER FUNDS
    # =====================================================

    wallet.locked_balance_usd += amount_usd

    wallet.save()

    # =====================================================
    # CREATE TRANSACTION
    # =====================================================

    transaction_obj = Transaction.objects.create(

        user=user,

        transaction_type='withdrawal',

        status='pin_verified',

        crypto_type=crypto_type,

        # =============================================
        # DISPLAY
        # =============================================

        display_currency=display_currency,

        display_amount=display_amount,

        # =============================================
        # INTERNAL USD LEDGER
        # =============================================

        amount_usd=amount_usd,

        # =============================================
        # CRYPTO
        # =============================================

        crypto_amount=crypto_amount,

        exchange_rate=rate.usd_rate,

        wallet_address=wallet_address,

        ip_address=None,

        device_info=None,
    )

    # =====================================================
    # CREATE WITHDRAWAL
    # =====================================================

    withdrawal = Withdrawal.objects.create(

        user=user,

        transaction=transaction_obj,
    )

    return withdrawal