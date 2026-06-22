# =========================================================
# SELLER WALLET MODELS
# seller_wallet/models.py
# =========================================================

import uuid

from decimal import Decimal

from django.db import models
from django.conf import settings
from django.utils import timezone


# =========================================================
# SELLER WALLET
# =========================================================

class SellerWallet(models.Model):

    id = models.UUIDField(

        primary_key=True,

        default=uuid.uuid4,

        editable=False,

    )

    user = models.OneToOneField(

        settings.AUTH_USER_MODEL,

        on_delete=models.CASCADE,

        related_name='seller_wallet',

    )

    available_balance = models.DecimalField(

        max_digits=20,

        decimal_places=2,

        default=Decimal('0.00'),

    )

    pending_balance = models.DecimalField(

        max_digits=20,

        decimal_places=2,

        default=Decimal('0.00'),

    )

    withdrawn_balance = models.DecimalField(

        max_digits=20,

        decimal_places=2,

        default=Decimal('0.00'),

    )

    total_earnings = models.DecimalField(

        max_digits=20,

        decimal_places=2,

        default=Decimal('0.00'),

    )

    total_orders = models.PositiveIntegerField(
        default=0
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        db_table = 'seller_wallet'

        ordering = ['-created_at']

    def __str__(self):

        return (
            f"{self.user} Seller Wallet"
        )

    # =====================================================
    # CREDIT PENDING
    # =====================================================

    def credit_pending(
        self,
        amount
    ):

        self.pending_balance += amount

        self.total_earnings += amount

        self.save()

    # =====================================================
    # RELEASE FUNDS
    # =====================================================

    def release_funds(
        self,
        amount
    ):

        if amount > self.pending_balance:

            raise Exception(
                'Insufficient pending balance.'
            )

        self.pending_balance -= amount

        self.available_balance += amount

        self.save()

    # =====================================================
    # WITHDRAW
    # =====================================================

    def withdraw(
        self,
        amount
    ):

        if amount > self.available_balance:

            raise Exception(
                'Insufficient balance.'
            )

        self.available_balance -= amount

        self.withdrawn_balance += amount

        self.save()


# =========================================================
# STORE EARNING
# =========================================================

class StoreEarning(models.Model):

    STATUS_CHOICES = [

        ('pending', 'Pending'),

        ('available', 'Available'),

        ('withdrawn', 'Withdrawn'),

    ]

    id = models.UUIDField(

        primary_key=True,

        default=uuid.uuid4,

        editable=False,

    )

    user = models.ForeignKey(

        settings.AUTH_USER_MODEL,

        on_delete=models.CASCADE,

        related_name='store_earnings',

    )

    store = models.ForeignKey(

        'newegg_app.Store',

        on_delete=models.CASCADE,

        related_name='earnings',

    )

    order = models.OneToOneField(

        'order.Order',

        on_delete=models.CASCADE,

        related_name='store_earning',

    )

    amount = models.DecimalField(

        max_digits=20,

        decimal_places=2,

    )

    status = models.CharField(

        max_length=20,

        choices=STATUS_CHOICES,

        default='pending',

    )

    description = models.TextField(
        blank=True,
        null=True
    )

    available_at = models.DateTimeField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        db_table = 'store_earning'

        ordering = ['-created_at']

    def __str__(self):

        return (
            f"{self.store.name} "
            f"- {self.amount}"
        )


# =========================================================
# SELLER TRANSACTION
# =========================================================

class SellerTransaction(models.Model):

    TRANSACTION_TYPES = [

        ('earning', 'Earning'),

        ('release', 'Release'),

        ('withdrawal', 'Withdrawal'),

    ]

    STATUS_CHOICES = [

        ('pending', 'Pending'),

        ('completed', 'Completed'),

        ('failed', 'Failed'),

    ]

    id = models.UUIDField(

        primary_key=True,

        default=uuid.uuid4,

        editable=False,

    )

    wallet = models.ForeignKey(

        SellerWallet,

        on_delete=models.CASCADE,

        related_name='transactions',

    )

    transaction_type = models.CharField(

        max_length=20,

        choices=TRANSACTION_TYPES,

    )

    status = models.CharField(

        max_length=20,

        choices=STATUS_CHOICES,

        default='completed',

    )

    amount = models.DecimalField(

        max_digits=20,

        decimal_places=2,

    )

    reference = models.CharField(

        max_length=255,

        blank=True,

        null=True,

    )

    description = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        db_table = 'seller_transaction'

        ordering = ['-created_at']

    def __str__(self):

        return (
            f"{self.wallet.user} "
            f"- {self.amount}"
        )


# =========================================================
# PAYOUT REQUEST
# =========================================================

class PayoutRequest(models.Model):

    STATUS_CHOICES = [

        ('pending', 'Pending'),

        ('approved', 'Approved'),

        ('rejected', 'Rejected'),

        ('paid', 'Paid'),

    ]

    id = models.UUIDField(

        primary_key=True,

        default=uuid.uuid4,

        editable=False,

    )

    wallet = models.ForeignKey(

        SellerWallet,

        on_delete=models.CASCADE,

        related_name='payout_requests',

    )

    amount = models.DecimalField(

        max_digits=20,

        decimal_places=2,

    )

    wallet_address = models.CharField(
        max_length=255
    )

    crypto_type = models.CharField(
        max_length=20,
        default='USDT'
    )

    status = models.CharField(

        max_length=20,

        choices=STATUS_CHOICES,

        default='pending',

    )

    approved_at = models.DateTimeField(
        blank=True,
        null=True
    )

    paid_at = models.DateTimeField(
        blank=True,
        null=True
    )

    admin_note = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        db_table = 'payout_request'

        ordering = ['-created_at']

    def __str__(self):

        return (
            f"{self.wallet.user} "
            f"- {self.amount}"
        )