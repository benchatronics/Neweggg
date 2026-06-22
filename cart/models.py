# =========================================================
# CART MODELS
# cart/models.py
# =========================================================
from accounts.models import CustomerAddress
import uuid

from decimal import Decimal

from django.db import models
from django.conf import settings
from django.utils import timezone


User = settings.AUTH_USER_MODEL




# =========================================================
# CART
# =========================================================

class Cart(models.Model):

    STATUS_CHOICES = [

        ('active', 'Active'),

        ('staff_paid', 'Staff Paid'),

        ('customer_notified', 'Customer Notified'),

        ('waiting_approval', 'Waiting Approval'),

        ('customer_paid', 'Customer Paid'),

        ('completed', 'Completed'),

        ('abandoned', 'Abandoned'),

       ]

    # =====================================================
    # CART SOURCES
    # =====================================================

    SOURCE_ADMIN = 'admin'

    SOURCE_STAFF = 'staff'

    SOURCE_CUSTOMER = 'customer'

    CART_SOURCES = (

        (SOURCE_ADMIN, 'Admin'),

        (SOURCE_STAFF, 'Staff'),

        (SOURCE_CUSTOMER, 'Customer'),

    )

    id = models.UUIDField(

        primary_key=True,

        default=uuid.uuid4,

        editable=False,

    )

    # =====================================================
    # CUSTOMER
    # =====================================================

    #user = models.OneToOneField(

        #User,

        #on_delete=models.CASCADE,

        #related_name='cart',)

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='carts',
        )

    # =====================================================
    # STORE
    # =====================================================

    store = models.ForeignKey(

        'newegg_app.Store',

        on_delete=models.CASCADE,

        related_name='carts',

    )

    # =====================================================
    # SHIPPING ADDRESS
    # =====================================================

    shipping_address = models.ForeignKey(

    CustomerAddress,

    on_delete=models.SET_NULL,

    null=True,

    blank=True,

    related_name="orders",
    )

    # =====================================================
    # STAFF / ADMIN MANAGEMENT
    # =====================================================

    created_by = models.ForeignKey(

        User,

        on_delete=models.SET_NULL,

        null=True,

        blank=True,

        related_name='created_carts',

    )

    assigned_staff = models.ForeignKey(

        User,

        on_delete=models.SET_NULL,

        null=True,

        blank=True,

        related_name='managed_carts',

    )

    cart_source = models.CharField(

        max_length=20,

        choices=CART_SOURCES,

        default=SOURCE_STAFF,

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
    # STATUS
    # =====================================================

    status = models.CharField(

        max_length=20,

        choices=STATUS_CHOICES,

        default='active',

    )

    # =====================================================
    # TOTALS
    # =====================================================

    # amount staff paid

    total_staff_cost = models.DecimalField(

        max_digits=14,

        decimal_places=2,

        default=Decimal('0.00'),

    )

    # total profit earned

    total_profit = models.DecimalField(

        max_digits=14,

        decimal_places=2,

        default=Decimal('0.00'),

    )

    # amount customer will pay

    customer_total = models.DecimalField(

        max_digits=14,

        decimal_places=2,

        default=Decimal('0.00'),

    )

    total_quantity = models.PositiveIntegerField(
        default=0
    )

    total_items = models.PositiveIntegerField(
        default=0
    )


    # =====================================================
    # FLAGS
    # =====================================================

    is_active = models.BooleanField(
        default=True
    )

    # =====================================================
    # DATES
    # =====================================================

    checked_out_at = models.DateTimeField(
        null=True,
        blank=True
    )

    staff_paid_at = models.DateTimeField(

    null=True,

    blank=True,
    )

    customer_paid_at = models.DateTimeField(

    null=True,

    blank=True,
    )
    completed_at = models.DateTimeField(

    null=True,

    blank=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        db_table = 'cart'

        ordering = ['-updated_at']

        indexes = [

            models.Index(fields=['status']),

            models.Index(fields=['assigned_staff']),

            models.Index(fields=['created_by']),

            models.Index(fields=['cart_source']),

        ]

    def __str__(self):

        return f"{self.user} Cart"

    # =====================================================
    # CALCULATE TOTALS
    # =====================================================

    def calculate_totals(self):

        total_staff_cost = Decimal('0.00')

        total_profit = Decimal('0.00')

        customer_total = Decimal('0.00')

        total_quantity = 0

        total_items = 0

        for item in self.items.all():

            total_staff_cost += (

                item.staff_cost

                * item.quantity

            )

            total_profit += (

                item.profit

                * item.quantity

            )

            customer_total += (

                item.customer_price

                * item.quantity

            )

            total_quantity += item.quantity

            total_items += 1

        self.total_staff_cost = (

            total_staff_cost

        )

        self.total_profit = (

            total_profit

        )

        self.customer_total = (

            customer_total

        )

        self.total_quantity = (

            total_quantity

        )

        self.total_items = (

            total_items

        )

        self.save(

            update_fields=[

                'total_staff_cost',

                'total_profit',

                'customer_total',

                'total_quantity',

                'total_items',

                'updated_at',

            ]

        )

        return self.customer_total
    # =====================================================
    # CLEAR CART
    # =====================================================
    def clear(self):
        self.items.all().delete()
        self.total_staff_cost = Decimal('0.00')
        self.total_profit = Decimal('0.00')
        self.customer_total = Decimal('0.00')
        self.total_quantity = 0
        self.total_items = 0
        self.save()
    # =====================================================
    # CHECKOUT
    # =====================================================

    def mark_checked_out(self):
        self.status = 'staff_paid'
        self.checked_out_at = timezone.now()

        self.save(

        update_fields=[

            'status',

            'checked_out_at',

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
# CART ITEM
# =========================================================

class CartItem(models.Model):

    id = models.UUIDField(

        primary_key=True,

        default=uuid.uuid4,

        editable=False,

    )

    # =====================================================
    # RELATIONS
    # =====================================================

    cart = models.ForeignKey(

        Cart,

        on_delete=models.CASCADE,

        related_name='items',

    )

    store_product = models.ForeignKey(

        'newegg_app.StoreProduct',

        on_delete=models.CASCADE,

        related_name='cart_items',

    )

    # =====================================================
    # OPTIONS
    # =====================================================

    quantity = models.PositiveIntegerField(
        default=1
    )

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

    # =====================================================
    # MONEY
    # =====================================================

    # amount staff pays

    staff_cost = models.DecimalField(

        max_digits=14,

        decimal_places=2,

        default=Decimal("0.00"),

    )

    # profit per item

    profit = models.DecimalField(

        max_digits=14,

        decimal_places=2,

        default=Decimal("0.00"),

    )

    # amount customer pays

    customer_price = models.DecimalField(

        max_digits=14,

        decimal_places=2,

        default=Decimal("0.00"),

    )

    # total customer payment

    total_price = models.DecimalField(

        max_digits=14,

        decimal_places=2,

        default=Decimal("0.00"),

    )

    # =====================================================
    # DATES
    # =====================================================

    added_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        db_table = 'cart_item'

        ordering = ['-added_at']

        unique_together = (

            'cart',

            'store_product',

            'size',

            'color',

        )

    def __str__(self):

        return (

            f"{self.store_product.name} "

            f"x {self.quantity}"

        )

    # =====================================================
    # SAVE
    # =====================================================

    def save(self, *args, **kwargs):

        self.total_price = (

            self.customer_price

            * self.quantity

        )

        super().save(*args, **kwargs)

    # =====================================================
    # DELETE
    # =====================================================

    def delete(self, *args, **kwargs):

        cart = self.cart

        super().delete(*args, **kwargs)

        cart.calculate_totals()

# =========================================================
# SAVED ITEMS / WISHLIST
# =========================================================

class SavedItem(models.Model):

    id = models.UUIDField(

        primary_key=True,

        default=uuid.uuid4,

        editable=False,

    )

    user = models.ForeignKey(

        User,

        on_delete=models.CASCADE,

        related_name='saved_items',

    )

    store_product = models.ForeignKey(

        'newegg_app.StoreProduct',

        on_delete=models.CASCADE,

        related_name='saved_by_users',

    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        db_table = 'saved_item'

        ordering = ['-created_at']

        unique_together = (

            'user',

            'store_product',

        )

    def __str__(self):

        return (

            f"{self.user} saved "

            f"{self.store_product.name}"

        )