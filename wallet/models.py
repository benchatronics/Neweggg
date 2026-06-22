#wallet/models.py
from decimal import Decimal
import uuid

from django.conf import settings
from django.db import models
from django.utils import timezone
from django.contrib.auth.hashers import (
    make_password,
    check_password
)


User = settings.AUTH_USER_MODEL


# =========================================================
# WALLET
# =========================================================

class Wallet(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='wallet'
    )

    # prefferred currency
    preferred_currency = models.CharField(
    max_length=10,
    choices=(
        ("USD", "USD"),
        ("EUR", "EUR"),
        ("GBP", "GBP"),
    ),
    default="USD"
    )

    # Main internal ledger
    balance_usd = models.DecimalField(
        max_digits=20,
        decimal_places=2,
        default=Decimal('0.00')
    )

    # Locked while withdrawal pending
    locked_balance_usd = models.DecimalField(
        max_digits=20,
        decimal_places=2,
        default=Decimal('0.00')
    )

    total_deposited = models.DecimalField(
        max_digits=20,
        decimal_places=2,
        default=Decimal('0.00')
    )

    total_withdrawn = models.DecimalField(
        max_digits=20,
        decimal_places=2,
        default=Decimal('0.00')
    )

    total_profit = models.DecimalField(
        max_digits=20,
        decimal_places=2,
        default=Decimal('0.00')
    )

    total_bonus = models.DecimalField(
        max_digits=20,
        decimal_places=2,
        default=Decimal('0.00')
    )

    total_referral_bonus = models.DecimalField(
        max_digits=20,
        decimal_places=2,
        default=Decimal('0.00')
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    @property
    def available_balance(self):
        return self.balance_usd - self.locked_balance_usd

    def __str__(self):
        return f"{self.user} Wallet"


# =========================================================
# WITHDRAWAL PIN
# =========================================================

class WithdrawalPIN(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='withdrawal_pin'
    )

    pin_hash = models.CharField(max_length=255, blank=True, null=True)

    failed_attempts = models.PositiveIntegerField(default=0)

    is_locked = models.BooleanField(default=False)

    last_attempt_at = models.DateTimeField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def set_pin(self, raw_pin):
        self.pin_hash = make_password(raw_pin)

    def verify_pin(self, raw_pin):

        if self.is_locked:
            return False

        valid = check_password(raw_pin, self.pin_hash)

        if valid:
            self.failed_attempts = 0
            self.save()
            return True

        self.failed_attempts += 1
        self.last_attempt_at = timezone.now()

        if self.failed_attempts >= 5:
            self.is_locked = True

        self.save()

        return False

    def __str__(self):
        return f"{self.user} PIN"


# =========================================================
# ADMIN CRYPTO WALLET
# =========================================================

class CryptoWallet(models.Model):

    CRYPTO_CHOICES = (
        ('BTC', 'Bitcoin'),
        ('ETH', 'Ethereum'),
        ('USDT', 'USDT'),
    )

    NETWORK_CHOICES = (
        ('BTC', 'Bitcoin'),
        ('ERC20', 'Ethereum ERC20'),
        ('TRC20', 'TRON TRC20'),
        ('BEP20', 'BEP20'),
    )

    crypto = models.CharField(
        max_length=20,
        choices=CRYPTO_CHOICES
    )

    network = models.CharField(
        max_length=20,
        choices=NETWORK_CHOICES
    )

    wallet_address = models.CharField(max_length=255)

    qr_code = models.ImageField(
        upload_to='wallet_qr_codes/',
        blank=True,
        null=True
    )

    minimum_deposit = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        default=Decimal('0.00')
    )

    minimum_withdrawal = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        default=Decimal('0.00')
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.crypto} - {self.network}"



# =========================================================
# TRANSACTION
# =========================================================

class Transaction(models.Model):

    TRANSACTION_TYPES = (
        ('deposit', 'Deposit'),
        ('withdrawal', 'Withdrawal'),
        ('bonus', 'Bonus'),
        ('referral', 'Referral'),
        ('customer_payment', 'Customer Payment'),
        ('goods_purchase', 'Goods Purchase'),
        ('order_profit', 'Order Profit'),
        ('order_credit', 'Order Credit'),
    )

    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('pin_verified', 'PIN Verified'),
        ('under_review', 'Under Review'),
        ('approved', 'Approved'),
        ('sent', 'Sent'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('rejected', 'Rejected'),
        ('cancelled', 'Cancelled'),
    )

    CRYPTO_CHOICES = (
        ('BTC', 'Bitcoin'),
        ('ETH', 'Ethereum'),
        ('USDT', 'USDT'),
    )

    DISPLAY_CURRENCIES = (
        ('USD', 'USD'),
        ('EUR', 'EUR'),
        ('GBP', 'GBP'),
    )

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='transactions'
    )

    transaction_type = models.CharField(
        max_length=20,
        choices=TRANSACTION_TYPES
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    crypto_type = models.CharField(
        max_length=20,
        choices=CRYPTO_CHOICES
    )

    # =====================================================
    # DISPLAY CURRENCY
    # =====================================================

    display_currency = models.CharField(
        max_length=10,
        choices=DISPLAY_CURRENCIES,
        default='USD'
    )

    # =====================================================
    # ORIGINAL USER AMOUNT
    # Example:
    # User enters €100
    # display_amount = 100
    # =====================================================

    display_amount = models.DecimalField(
        max_digits=20,
        decimal_places=2,
        default=Decimal('0.00')
    )

    # =====================================================
    # INTERNAL USD LEDGER
    # Example:
    # €100 -> $108 internally
    # =====================================================

    amount_usd = models.DecimalField(
        max_digits=20,
        decimal_places=2
    )

    # =====================================================
    # CRYPTO DETAILS
    # =====================================================

    crypto_amount = models.DecimalField(
        max_digits=30,
        decimal_places=10
    )

    exchange_rate = models.DecimalField(
        max_digits=30,
        decimal_places=10
    )

    wallet_address = models.CharField(
        max_length=255
    )

    txid = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    blockchain_confirmations = models.PositiveIntegerField(
        default=0
    )

    # =====================================================
    # NOTES
    # =====================================================

    note = models.TextField(
        blank=True,
        null=True
    )

    admin_note = models.TextField(
        blank=True,
        null=True
    )

    # =====================================================
    # SECURITY
    # =====================================================

    ip_address = models.GenericIPAddressField(
        blank=True,
        null=True
    )

    device_info = models.TextField(
        blank=True,
        null=True
    )

    # =====================================================
    # TIMESTAMPS
    # =====================================================

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    completed_at = models.DateTimeField(
        blank=True,
        null=True
    )

    class Meta:

        ordering = ['-created_at']

    # =====================================================
    # CURRENCY SYMBOL
    # =====================================================

    @property
    def currency_symbol(self):

        symbols = {

            'USD': '$',

            'EUR': '€',

            'GBP': '£',

        }

        return symbols.get(
            self.display_currency,
            '$'
        )

    # =====================================================
    # FORMATTED DISPLAY
    # =====================================================

    @property
    def formatted_display_amount(self):

        return (
            f"{self.currency_symbol}"
            f"{self.display_amount}"
        )

    def __str__(self):

        return str(self.id)

# =========================================================
# DEPOSIT
# =========================================================

class Deposit(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='deposits'
    )

    transaction = models.OneToOneField(
        Transaction,
        on_delete=models.CASCADE,
        related_name='deposit'
    )

    deposit_wallet = models.ForeignKey(
        CryptoWallet,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    proof = models.ImageField(
        upload_to='deposit_proofs/',
        blank=True,
        null=True
    )

    is_confirmed = models.BooleanField(default=False)

    confirmed_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='confirmed_deposits'
    )

    confirmed_at = models.DateTimeField(
        blank=True,
        null=True
    )

    def confirm_deposit(self):

        if self.is_confirmed:
            return

        wallet = self.user.wallet

        wallet.balance_usd += self.transaction.amount_usd
        wallet.total_deposited += self.transaction.amount_usd

        wallet.save()

        self.is_confirmed = True
        self.confirmed_at = timezone.now()

        self.transaction.status = 'completed'
        self.transaction.completed_at = timezone.now()

        self.transaction.save()

        self.save()

    def __str__(self):
        return f"Deposit - {self.user}"


# =========================================================
# WITHDRAWAL
# =========================================================

class Withdrawal(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='withdrawals'
    )

    transaction = models.OneToOneField(
        Transaction,
        on_delete=models.CASCADE,
        related_name='withdrawal'
    )

    approved = models.BooleanField(default=False)

    rejected = models.BooleanField(default=False)

    sent = models.BooleanField(default=False)

    approved_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='approved_withdrawals'
    )

    approved_at = models.DateTimeField(
        blank=True,
        null=True
    )

    sent_at = models.DateTimeField(
        blank=True,
        null=True
    )

    rejection_reason = models.TextField(
        blank=True,
        null=True
    )

    tx_hash = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    network_fee = models.DecimalField(
        max_digits=20,
        decimal_places=8,
        default=Decimal('0.00')
    )

    # =====================================================
    # APPROVE WITHDRAWAL
    # =====================================================

    def approve_withdrawal(
        self,
        admin_user=None
    ):

        if self.approved:
            return

        if self.rejected:

            raise Exception(
                'Rejected withdrawal cannot be approved.'
            )

        self.approved = True

        self.rejected = False

        self.approved_by = admin_user

        self.approved_at = timezone.now()

        # =================================================
        # UPDATE TRANSACTION
        # =================================================

        self.transaction.status = 'approved'

        self.transaction.save()

        self.save()

    # =====================================================
    # COMPLETE WITHDRAWAL
    # =====================================================

    def complete_withdrawal(
        self,
        tx_hash=None
    ):

        if self.sent:
            return

        if self.rejected:

            raise Exception(
                'Rejected withdrawal cannot be completed.'
            )

        wallet = self.user.wallet

        amount = self.transaction.amount_usd

        # =================================================
        # REMOVE LOCKED FUNDS
        # =================================================

        wallet.locked_balance_usd -= amount

        # SAFETY
        if wallet.locked_balance_usd < 0:

            wallet.locked_balance_usd = 0

        # =================================================
        # REMOVE MAIN BALANCE
        # =================================================

        wallet.balance_usd -= amount

        # SAFETY
        if wallet.balance_usd < 0:

            wallet.balance_usd = 0

        # =================================================
        # TRACK TOTAL WITHDRAWN
        # =================================================

        wallet.total_withdrawn += amount

        wallet.save()

        # =================================================
        # UPDATE WITHDRAWAL
        # =================================================

        self.sent = True

        self.approved = True

        self.rejected = False

        self.sent_at = timezone.now()

        self.tx_hash = tx_hash

        # =================================================
        # UPDATE TRANSACTION
        # =================================================

        self.transaction.status = 'completed'

        self.transaction.completed_at = timezone.now()

        self.transaction.save()

        self.save()

    # =====================================================
    # REJECT WITHDRAWAL
    # =====================================================

    def reject_withdrawal(
        self,
        reason=None,
        admin_user=None
    ):

        if self.rejected:
            return

        if self.sent:

            raise Exception(
                'Completed withdrawal cannot be rejected.'
            )

        wallet = self.user.wallet

        amount = self.transaction.amount_usd

        # =================================================
        # RETURN LOCKED FUNDS
        # =================================================

        wallet.locked_balance_usd -= amount

        # SAFETY
        if wallet.locked_balance_usd < 0:

            wallet.locked_balance_usd = 0

        wallet.save()

        # =================================================
        # UPDATE WITHDRAWAL
        # =================================================

        self.rejected = True

        self.approved = False

        self.sent = False

        self.rejection_reason = reason

        # =================================================
        # UPDATE TRANSACTION
        # =================================================

        self.transaction.status = 'rejected'

        self.transaction.admin_note = reason

        self.transaction.save()

        self.save()

    def __str__(self):

        return f"Withdrawal - {self.user}"

# =========================================================
# NOTIFICATIONS
# =========================================================

class Notification(models.Model):

    NOTIFICATION_TYPES = (
        ('deposit', 'Deposit'),
        ('withdrawal', 'Withdrawal'),
        ('security', 'Security'),
        ('system', 'System'),
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='notifications'
    )

    notification_type = models.CharField(
        max_length=20,
        choices=NOTIFICATION_TYPES
    )

    title = models.CharField(max_length=255)

    message = models.TextField()

    is_read = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# =========================================================
# AUDIT LOG
# =========================================================

class AuditLog(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    action = models.CharField(max_length=255)

    ip_address = models.GenericIPAddressField(
        null=True,
        blank=True
    )

    metadata = models.JSONField(
        default=dict,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.action


# =========================================================
# EXCHANGE RATE
# =========================================================

class ExchangeRate(models.Model):

    CRYPTO_CHOICES = (
        ('BTC', 'Bitcoin'),
        ('ETH', 'Ethereum'),
        ('USDT', 'USDT'),
    )

    crypto = models.CharField(
        max_length=20,
        choices=CRYPTO_CHOICES
    )

    usd_rate = models.DecimalField(
        max_digits=30,
        decimal_places=10
    )

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.crypto} - ${self.usd_rate}"


# =========================================================
# FIAT EXCHANGE RATES
# =========================================================

class FiatRate(models.Model):

    CURRENCY_CHOICES = (

        ('USD', 'USD'),

        ('EUR', 'EUR'),

        ('GBP', 'GBP'),

    )

    currency = models.CharField(
        max_length=10,
        choices=CURRENCY_CHOICES,
        unique=True
    )

    # =============================================
    # HOW MUCH 1 UNIT = USD
    # Example:
    # EUR = 1.08
    # GBP = 1.27
    # =============================================

    usd_rate = models.DecimalField(
        max_digits=20,
        decimal_places=8
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):

        return (
            f"{self.currency} "
            f"→ ${self.usd_rate}"
        )

# =========================================================
# RECEIPTS
# =========================================================

class Receipt(models.Model):

    transaction = models.OneToOneField(
        Transaction,
        on_delete=models.CASCADE,
        related_name='receipt'
    )

    receipt_number = models.CharField(
        max_length=100,
        unique=True
    )

    pdf = models.FileField(
        upload_to='receipts/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.receipt_number