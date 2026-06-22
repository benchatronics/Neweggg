# =========================================================
# SELLER WALLET SERVICES
# seller_wallet/services.py
# =========================================================

from decimal import Decimal

from django.db import transaction
from django.utils import timezone

from seller_wallet.models import (

    SellerWallet,

    StoreEarning,

    SellerTransaction,

    PayoutRequest,
)

from wallet.models import (
    Notification,
)


# =========================================================
# GET OR CREATE SELLER WALLET
# =========================================================

def get_or_create_seller_wallet(
    *,
    user,
):

    wallet, created = (
        SellerWallet.objects.get_or_create(
            user=user
        )
    )

    return wallet


# =========================================================
# CREDIT STORE EARNING
# =========================================================

@transaction.atomic
def credit_store_earning(
    *,
    order,
):

    # =====================================================
    # GET STORE OWNER
    # =====================================================

    store = order.store

    seller = store.user

    # =====================================================
    # GET WALLET
    # =====================================================

    wallet = get_or_create_seller_wallet(
        user=seller
    )

    amount = order.profit

    # =====================================================
    # VALIDATE
    # =====================================================

    if amount <= Decimal('0.00'):

        raise Exception(
            'Invalid earning amount.'
        )

    # =====================================================
    # CREATE EARNING
    # =====================================================

    earning = StoreEarning.objects.create(

        user=seller,

        store=store,

        order=order,

        amount=amount,

        status='pending',

        description=(

            f'Earning from order '

            f'{order.order_number}'

        )

    )

    # =====================================================
    # CREDIT PENDING BALANCE
    # =====================================================

    wallet.pending_balance += amount

    wallet.total_earnings += amount

    wallet.total_orders += 1

    wallet.save()

    # =====================================================
    # CREATE TRANSACTION
    # =====================================================

    SellerTransaction.objects.create(

        wallet=wallet,

        transaction_type='earning',

        status='completed',

        amount=amount,

        reference=order.order_number,

        description=(

            f'Pending earning from '

            f'order {order.order_number}'

        )

    )

    # =====================================================
    # CREATE NOTIFICATION
    # =====================================================

    Notification.objects.create(

        user=seller,

        notification_type='system',

        title='New Store Earning',

        message=(

            f'You received a pending '

            f'earning of ${amount} '

            f'from order '

            f'{order.order_number}.'

        )

    )

    return earning


# =========================================================
# RELEASE STORE EARNING
# =========================================================

@transaction.atomic
def release_store_earning(
    *,
    order,
):

    try:

        earning = StoreEarning.objects.select_related(

            'user',

            'store',

        ).get(
            order=order
        )

    except StoreEarning.DoesNotExist:

        raise Exception(
            'Store earning not found.'
        )

    # =====================================================
    # VALIDATE STATUS
    # =====================================================

    if earning.status != 'pending':

        raise Exception(
            'Earning already released.'
        )

    # =====================================================
    # GET WALLET
    # =====================================================

    wallet = get_or_create_seller_wallet(
        user=earning.user
    )

    amount = earning.amount

    # =====================================================
    # MOVE BALANCE
    # =====================================================

    if wallet.pending_balance < amount:

        raise Exception(
            'Invalid pending balance.'
        )

    wallet.pending_balance -= amount

    wallet.available_balance += amount

    wallet.save()

    # =====================================================
    # UPDATE EARNING
    # =====================================================

    earning.status = 'available'

    earning.available_at = (
        timezone.now()
    )

    earning.save()

    # =====================================================
    # CREATE TRANSACTION
    # =====================================================

    SellerTransaction.objects.create(

        wallet=wallet,

        transaction_type='release',

        status='completed',

        amount=amount,

        reference=order.order_number,

        description=(

            f'Earning released for '

            f'order {order.order_number}'

        )

    )

    # =====================================================
    # NOTIFICATION
    # =====================================================

    Notification.objects.create(

        user=earning.user,

        notification_type='system',

        title='Funds Released',

        message=(

            f'${amount} has been '

            f'moved to your '

            f'available balance.'

        )

    )

    return earning


# =========================================================
# CREATE PAYOUT REQUEST
# =========================================================

@transaction.atomic
def create_payout_request(
    *,
    user,
    amount,
    wallet_address,
    crypto_type='USDT',
):

    # =====================================================
    # GET WALLET
    # =====================================================

    wallet = get_or_create_seller_wallet(
        user=user
    )

    # =====================================================
    # VALIDATE BALANCE
    # =====================================================

    if amount > wallet.available_balance:

        raise Exception(
            'Insufficient balance.'
        )

    # =====================================================
    # CREATE REQUEST
    # =====================================================

    payout = PayoutRequest.objects.create(

        wallet=wallet,

        amount=amount,

        wallet_address=wallet_address,

        crypto_type=crypto_type,

        status='pending',

    )

    # =====================================================
    # LOCK FUNDS
    # =====================================================

    wallet.available_balance -= amount

    wallet.save()

    # =====================================================
    # TRANSACTION
    # =====================================================

    SellerTransaction.objects.create(

        wallet=wallet,

        transaction_type='withdrawal',

        status='pending',

        amount=amount,

        reference=str(payout.id),

        description='Withdrawal request.'

    )

    return payout


# =========================================================
# APPROVE PAYOUT REQUEST
# =========================================================

@transaction.atomic
def approve_payout_request(
    *,
    payout_request,
    admin_note='',
):

    # =====================================================
    # VALIDATE STATUS
    # =====================================================

    if payout_request.status != 'pending':

        raise Exception(
            'Invalid payout status.'
        )

    payout_request.status = 'approved'

    payout_request.admin_note = (
        admin_note
    )

    payout_request.approved_at = (
        timezone.now()
    )

    payout_request.save()

    # =====================================================
    # NOTIFICATION
    # =====================================================

    Notification.objects.create(

        user=payout_request.wallet.user,

        notification_type='system',

        title='Payout Approved',

        message=(

            f'Your payout request '

            f'for ${payout_request.amount} '

            f'was approved.'

        )

    )

    return payout_request


# =========================================================
# REJECT PAYOUT REQUEST
# =========================================================

@transaction.atomic
def reject_payout_request(
    *,
    payout_request,
    admin_note='',
):

    # =====================================================
    # VALIDATE STATUS
    # =====================================================

    if payout_request.status != 'pending':

        raise Exception(
            'Invalid payout status.'
        )

    wallet = payout_request.wallet

    # =====================================================
    # RETURN BALANCE
    # =====================================================

    wallet.available_balance += (
        payout_request.amount
    )

    wallet.save()

    # =====================================================
    # UPDATE REQUEST
    # =====================================================

    payout_request.status = 'rejected'

    payout_request.admin_note = (
        admin_note
    )

    payout_request.save()

    # =====================================================
    # NOTIFICATION
    # =====================================================

    Notification.objects.create(

        user=wallet.user,

        notification_type='system',

        title='Payout Rejected',

        message=(

            f'Your payout request '

            f'for ${payout_request.amount} '

            f'was rejected.'

        )

    )

    return payout_request


# =========================================================
# MARK PAYOUT PAID
# =========================================================

@transaction.atomic
def mark_payout_paid(
    *,
    payout_request,
):

    # =====================================================
    # VALIDATE STATUS
    # =====================================================

    if payout_request.status != 'approved':

        raise Exception(
            'Payout not approved.'
        )

    wallet = payout_request.wallet

    amount = payout_request.amount

    # =====================================================
    # UPDATE PAYOUT
    # =====================================================

    payout_request.status = 'paid'

    payout_request.paid_at = (
        timezone.now()
    )

    payout_request.save()

    # =====================================================
    # UPDATE WALLET
    # =====================================================

    wallet.withdrawn_balance += amount

    wallet.save()

    # =====================================================
    # UPDATE TRANSACTION
    # =====================================================

    SellerTransaction.objects.filter(

        reference=str(
            payout_request.id
        ),

        transaction_type='withdrawal',

    ).update(
        status='completed'
    )

    # =====================================================
    # NOTIFICATION
    # =====================================================

    Notification.objects.create(

        user=wallet.user,

        notification_type='system',

        title='Payout Sent',

        message=(

            f'Your payout of '

            f'${amount} '

            f'has been processed.'

        )

    )

    return payout_request