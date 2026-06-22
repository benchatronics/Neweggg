# =========================================================
# order/models.py
# =========================================================

import uuid

from decimal import Decimal

from django.conf import settings
from django.db import models
from django.utils import timezone


User = settings.AUTH_USER_MODEL


# =========================================================
# ORDER
# =========================================================

class Order(models.Model):

    # =====================================================
    # STATUS
    # =====================================================

    STATUS_PENDING = 'pending'

    STATUS_PIN_VERIFIED = 'pin_verified'

    STATUS_PROCESSING = 'processing'

    STATUS_PURCHASED = 'purchased'

    STATUS_SHIPPED = 'shipped'

    STATUS_DELIVERED = 'delivered'

    STATUS_COMPLETED = 'completed'

    STATUS_CANCELLED = 'cancelled'

    STATUS_FAILED = 'failed'

    STATUS_REFUNDED = 'refunded'

    ORDER_STATUS = (

        (STATUS_PENDING, 'Pending'),

        (STATUS_PIN_VERIFIED, 'PIN Verified'),

        (STATUS_PROCESSING, 'Processing'),

        (STATUS_PURCHASED, 'Purchased'),

        (STATUS_SHIPPED, 'Shipped'),

        (STATUS_DELIVERED, 'Delivered'),

        (STATUS_COMPLETED, 'Completed'),

        (STATUS_CANCELLED, 'Cancelled'),

        (STATUS_FAILED, 'Failed'),

        (STATUS_REFUNDED, 'Refunded'),

    )

    # =====================================================
    # PAYMENT METHODS
    # =====================================================

    PAYMENT_WALLET = 'wallet'

    PAYMENT_BANK = 'bank'

    PAYMENT_METHODS = (

        (PAYMENT_WALLET, 'Wallet'),

        (PAYMENT_BANK, 'Bank'),

    )

    # =====================================================
    # PAYMENT STATUS
    # =====================================================

    PAYMENT_UNPAID = 'unpaid'

    PAYMENT_PAID = 'paid'

    PAYMENT_FAILED = 'failed'

    PAYMENT_REFUNDED = 'refunded'

    PAYMENT_STATUS = (

        (PAYMENT_UNPAID, 'Unpaid'),

        (PAYMENT_PAID, 'Paid'),

        (PAYMENT_FAILED, 'Failed'),

        (PAYMENT_REFUNDED, 'Refunded'),

    )

    # =====================================================
    # ORDER SOURCE
    # =====================================================

    SOURCE_ADMIN = 'admin'

    SOURCE_STAFF = 'staff'

    SOURCE_CUSTOMER = 'customer'

    ORDER_SOURCES = (

        (SOURCE_ADMIN, 'Admin'),

        (SOURCE_STAFF, 'Staff'),

        (SOURCE_CUSTOMER, 'Customer'),

    )

    # =====================================================
    # IDENTITY
    # =====================================================

    id = models.UUIDField(

        primary_key=True,

        default=uuid.uuid4,

        editable=False

    )

    order_number = models.CharField(

        max_length=50,

        unique=True,

        db_index=True

    )

    # =====================================================
    # CUSTOMER
    # =====================================================

    user = models.ForeignKey(

        User,

        on_delete=models.CASCADE,

        related_name='orders'

    )

    customer_name = models.CharField(
        max_length=255
    )

    customer_email = models.EmailField()

    customer_phone = models.CharField(
        max_length=50
    )

    # =====================================================
    # STAFF MANAGEMENT
    # =====================================================

    created_by = models.ForeignKey(

        User,

        on_delete=models.SET_NULL,

        null=True,

        blank=True,

        related_name='created_orders'

    )

    assigned_staff = models.ForeignKey(

        User,

        on_delete=models.SET_NULL,

        null=True,

        blank=True,

        related_name='managed_orders'

    )

    order_source = models.CharField(

        max_length=20,

        choices=ORDER_SOURCES,

        default=SOURCE_STAFF

    )

    # =====================================================
    # STORE
    # =====================================================

    store = models.ForeignKey(

        'newegg_app.Store',

        on_delete=models.SET_NULL,

        null=True,

        blank=True,

        related_name='orders'

    )

    # =====================================================
    # SHIPPING
    # =====================================================

    shipping_address = models.TextField()

    shipping_city = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    shipping_state = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    shipping_country = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    shipping_postal_code = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    # =====================================================
    # PAYMENT
    # =====================================================

    payment_method = models.CharField(

        max_length=20,

        choices=PAYMENT_METHODS,

        default=PAYMENT_WALLET

    )

    payment_status = models.CharField(

        max_length=20,

        choices=PAYMENT_STATUS,

        default=PAYMENT_UNPAID

    )

    # =====================================================
    # ORDER STATUS
    # =====================================================

    status = models.CharField(

        max_length=30,

        choices=ORDER_STATUS,

        default=STATUS_PENDING

    )

    # =====================================================
    # MONEY
    # =====================================================

    buyer_paid = models.DecimalField(

        max_digits=20,

        decimal_places=2,

        default=Decimal('0.00')

    )

    purchase_amount = models.DecimalField(

        max_digits=20,

        decimal_places=2,

        default=Decimal('0.00')

    )

    profit = models.DecimalField(

        max_digits=20,

        decimal_places=2,

        default=Decimal('0.00')

    )

    subtotal = models.DecimalField(

        max_digits=20,

        decimal_places=2,

        default=Decimal('0.00')

    )

    tax = models.DecimalField(

        max_digits=20,

        decimal_places=2,

        default=Decimal('0.00')

    )

    shipping_fee = models.DecimalField(

        max_digits=20,

        decimal_places=2,

        default=Decimal('0.00')

    )

    total_charge = models.DecimalField(

        max_digits=20,

        decimal_places=2,

        default=Decimal('0.00')

    )

    # =====================================================
    # WALLET
    # =====================================================

    wallet_transaction = models.ForeignKey(

        'wallet.Transaction',

        on_delete=models.SET_NULL,

        null=True,

        blank=True,

        related_name='orders'

    )

    # =====================================================
    # CUSTOMER NOTIFICATION
    # =====================================================

    is_customer_notified = models.BooleanField(
        default=False
    )

    customer_notified_at = models.DateTimeField(

        null=True,

        blank=True

    )

    # =====================================================
    # FLAGS
    # =====================================================

    is_paid = models.BooleanField(
        default=False
    )

    is_processed = models.BooleanField(
        default=False
    )

    is_purchased = models.BooleanField(
        default=False
    )

    is_completed = models.BooleanField(
        default=False
    )

    is_cancelled = models.BooleanField(
        default=False
    )

    # =====================================================
    # NOTES
    # =====================================================

    admin_note = models.TextField(
        blank=True,
        null=True
    )

    # =====================================================
    # DATES
    # =====================================================

    purchased_at = models.DateTimeField(

        null=True,

        blank=True

    )

    completed_at = models.DateTimeField(

        null=True,

        blank=True

    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = ['-created_at']

        indexes = [

            models.Index(fields=['order_number']),

            models.Index(fields=['status']),

            models.Index(fields=['payment_status']),

            models.Index(fields=['assigned_staff']),

            models.Index(fields=['created_by']),

        ]

    def __str__(self):

        return self.order_number

    # =====================================================
    # CALCULATE TOTALS
    # =====================================================

    def calculate_totals(self):

        subtotal = Decimal('0.00')

        purchase_amount = Decimal('0.00')

        profit = Decimal('0.00')

        for item in self.items.all():

            subtotal += item.total_price

            purchase_amount += (
                item.total_purchase_amount
            )

            profit += item.total_profit

        self.subtotal = subtotal

        self.purchase_amount = (
            purchase_amount
        )

        self.profit = profit

        self.total_charge = (

            self.subtotal

            + self.tax

            + self.shipping_fee

        )

        self.buyer_paid = (
            self.total_charge
        )

        self.save(

            update_fields=[

                'subtotal',

                'purchase_amount',

                'profit',

                'total_charge',

                'buyer_paid',

                'updated_at',

            ]

        )

    # =====================================================
    # PAYMENT SUCCESS
    # =====================================================

    def mark_paid(self):

        self.payment_status = (
            self.PAYMENT_PAID
        )

        self.is_paid = True

        self.status = (
            self.STATUS_PROCESSING
        )

        self.save(

            update_fields=[

                'payment_status',

                'is_paid',

                'status',

                'updated_at',

            ]

        )

    # =====================================================
    # CUSTOMER NOTIFIED
    # =====================================================

    def mark_customer_notified(self):

        self.is_customer_notified = True

        self.customer_notified_at = (
            timezone.now()
        )

        self.save(

            update_fields=[

                'is_customer_notified',

                'customer_notified_at',

            ]

        )


# =========================================================
# ORDER ITEM
# =========================================================

class OrderItem(models.Model):

    id = models.UUIDField(

        primary_key=True,

        default=uuid.uuid4,

        editable=False

    )

    order = models.ForeignKey(

        Order,

        on_delete=models.CASCADE,

        related_name='items'

    )

    store_product = models.ForeignKey(

        'newegg_app.StoreProduct',

        on_delete=models.SET_NULL,

        null=True,

        blank=True,

        related_name='order_items'

    )

    # =====================================================
    # PRODUCT SNAPSHOT
    # =====================================================

    product_name = models.CharField(
        max_length=255
    )

    product_image = models.ImageField(

        upload_to='order/products/',

        null=True,

        blank=True

    )

    product_description = models.TextField(
        blank=True,
        null=True
    )

    product_category = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    # =====================================================
    # OPTIONS
    # =====================================================

    size = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    color = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    quantity = models.PositiveIntegerField(
        default=1
    )

    # =====================================================
    # MONEY
    # =====================================================

    unit_price = models.DecimalField(
        max_digits=20,
        decimal_places=2
    )

    purchase_price = models.DecimalField(
        max_digits=20,
        decimal_places=2,
        default=Decimal('0.00')
    )

    profit_per_unit = models.DecimalField(
        max_digits=20,
        decimal_places=2,
        default=Decimal('0.00')
    )

    total_price = models.DecimalField(
        max_digits=20,
        decimal_places=2,
        default=Decimal('0.00')
    )

    total_purchase_amount = models.DecimalField(
        max_digits=20,
        decimal_places=2,
        default=Decimal('0.00')
    )

    total_profit = models.DecimalField(
        max_digits=20,
        decimal_places=2,
        default=Decimal('0.00')
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = ['-created_at']

    def save(self, *args, **kwargs):

        self.total_price = (

            self.unit_price

            * self.quantity

        )

        self.total_purchase_amount = (

            self.purchase_price

            * self.quantity

        )

        self.total_profit = (

            self.total_price

            - self.total_purchase_amount

        )

        super().save(*args, **kwargs)

    def __str__(self):

        return (

            f"{self.product_name} "

            f"x {self.quantity}"

        )


# =========================================================
# ORDER PAYMENT
# =========================================================

class OrderPayment(models.Model):

    STATUS_PENDING = 'pending'

    STATUS_PAID = 'paid'

    STATUS_FAILED = 'failed'

    STATUS_REFUNDED = 'refunded'

    PAYMENT_STATUS = (

        (STATUS_PENDING, 'Pending'),

        (STATUS_PAID, 'Paid'),

        (STATUS_FAILED, 'Failed'),

        (STATUS_REFUNDED, 'Refunded'),

    )

    id = models.UUIDField(

        primary_key=True,

        default=uuid.uuid4,

        editable=False

    )

    order = models.OneToOneField(

        Order,

        on_delete=models.CASCADE,

        related_name='payment'

    )

    payment_method = models.CharField(
        max_length=20
    )

    status = models.CharField(

        max_length=30,

        choices=PAYMENT_STATUS,

        default=STATUS_PENDING

    )

    amount = models.DecimalField(

        max_digits=20,

        decimal_places=2

    )

    reference = models.CharField(

        max_length=255,

        blank=True,

        null=True

    )

    paid_at = models.DateTimeField(

        null=True,

        blank=True

    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def mark_paid(self):

        self.status = self.STATUS_PAID

        self.paid_at = timezone.now()

        self.save(

            update_fields=[

                'status',

                'paid_at',

                'updated_at',

            ]

        )

    def __str__(self):

        return (

            f"{self.order.order_number} "

            f"Payment"

        )


# =========================================================
# ORDER RECEIPT
# =========================================================

class OrderReceipt(models.Model):

    id = models.UUIDField(

        primary_key=True,

        default=uuid.uuid4,

        editable=False

    )

    order = models.OneToOneField(

        Order,

        on_delete=models.CASCADE,

        related_name='receipt'

    )

    receipt_number = models.CharField(

        max_length=100,

        unique=True

    )

    pdf = models.FileField(

        upload_to='receipts/',

        null=True,

        blank=True

    )

    generated_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        ordering = ['-generated_at']

    def __str__(self):

        return self.receipt_number


# =========================================================
# ORDER TIMELINE
# =========================================================

class OrderTimeline(models.Model):

    id = models.UUIDField(

        primary_key=True,

        default=uuid.uuid4,

        editable=False

    )

    order = models.ForeignKey(

        Order,

        on_delete=models.CASCADE,

        related_name='timeline'

    )

    status = models.CharField(
        max_length=100
    )

    note = models.TextField(
        blank=True,
        null=True
    )

    created_by = models.ForeignKey(

        User,

        on_delete=models.SET_NULL,

        null=True,

        blank=True

    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        ordering = ['-created_at']

    def __str__(self):

        return (

            f"{self.order.order_number} "

            f"- {self.status}"

        )


# =========================================================
# PURCHASE PIN SESSION
# =========================================================

class PurchasePINSession(models.Model):

    id = models.UUIDField(

        primary_key=True,

        default=uuid.uuid4,

        editable=False

    )

    user = models.ForeignKey(

        User,

        on_delete=models.CASCADE,

        related_name='purchase_pin_sessions'

    )

    order = models.OneToOneField(

        Order,

        on_delete=models.CASCADE,

        related_name='pin_session'

    )

    is_verified = models.BooleanField(
        default=False
    )

    verified_at = models.DateTimeField(

        null=True,

        blank=True

    )

    failed_attempts = models.PositiveIntegerField(
        default=0
    )

    is_locked = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = ['-created_at']

    def mark_verified(self):

        self.is_verified = True

        self.verified_at = timezone.now()

        self.save(

            update_fields=[

                'is_verified',

                'verified_at',

                'updated_at',

            ]

        )

    def increase_failed_attempts(self):

        self.failed_attempts += 1

        if self.failed_attempts >= 5:

            self.is_locked = True

        self.save(

            update_fields=[

                'failed_attempts',

                'is_locked',

                'updated_at',

            ]

        )

    def __str__(self):

        return (

            f"{self.user} "

            f"PIN Session"

        )