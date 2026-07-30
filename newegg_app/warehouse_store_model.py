# =========================================================
# WAREHOUSE + STORE MODELS
# newegg_app/warehouse_store_model.py
# =========================================================

from decimal import Decimal

from django.conf import settings
from django.db import models
from django.utils import timezone
from django.utils.text import slugify


# =========================================================
# STORE
# =========================================================

class Store(models.Model):

    owner = models.OneToOneField(

        settings.AUTH_USER_MODEL,

        on_delete=models.CASCADE,

        related_name="store",

    )

    name = models.CharField(
        max_length=150
    )

    logo = models.ImageField(

        upload_to="store_logos/",

        blank=True,

        null=True

    )

    # =====================================================
    # STATS
    # =====================================================

    rating = models.DecimalField(

        max_digits=3,

        decimal_places=1,

        default=4.7

    )

    rating_count = models.PositiveIntegerField(
        default=0
    )

    credit_score = models.PositiveIntegerField(
        default=300
    )

    followers = models.PositiveIntegerField(
        default=50
    )

    total_imports = models.PositiveIntegerField(
        default=0
    )

    total_orders = models.PositiveIntegerField(
        default=0
    )

    total_paid_orders = models.PositiveIntegerField(
        default=0
    )

    # =====================================================
    # STATUS
    # =====================================================

    is_verified = models.BooleanField(
        default=True
    )

    is_active = models.BooleanField(
        default=True
    )

    is_locked = models.BooleanField(
        default=False
    )

    admin_note = models.TextField(
        blank=True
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

    class Meta:

        ordering = ["-created_at"]

        indexes = [

            models.Index(fields=["created_at"]),

            models.Index(fields=["is_active"]),

            models.Index(fields=["is_verified"]),

        ]

    def __str__(self):

        return self.name


# =========================================================
# WAREHOUSE CATEGORY
# =========================================================
from parler.models import (
    TranslatableModel,
    TranslatedFields,
)
from parler.utils.context import switch_language


from django.utils.text import slugify
from parler.models import (
    TranslatableModel,
    TranslatedFields,
)
from parler.utils.context import switch_language


class WarehouseCategory(TranslatableModel):

    translations = TranslatedFields(

        name=models.CharField(
            max_length=100,
        ),

    )

    slug = models.SlugField(

        max_length=120,

        unique=True,

        blank=True,

    )

    image = models.ImageField(

        upload_to="warehouse_categories/",

        blank=True,

        null=True,

    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:

        verbose_name_plural = "Warehouse Categories"

    def save(self, *args, **kwargs):

        # Automatically generate slug from the English name
        if not self.slug:

            with switch_language(self, "en"):

                if self.name:

                    self.slug = slugify(self.name)

        super().save(*args, **kwargs)

    def __str__(self):

        return (
            self.safe_translation_getter(
                "name",
                any_language=True,
            )
            or "Unnamed Category"
        )


# =========================================================
# WAREHOUSE PRODUCT
# =========================================================

class WarehouseProduct(TranslatableModel):

    translations = TranslatedFields(

        name=models.CharField(
            max_length=150,
        ),

        description=models.TextField(
            blank=True,
        ),

    )

    category = models.ForeignKey(

        WarehouseCategory,

        on_delete=models.SET_NULL,

        null=True,

        blank=True,

        related_name="warehouse_products",

    )

    slug = models.SlugField(

        max_length=180,

        unique=True,

        blank=True,

    )

    image = models.ImageField(

        upload_to="warehouse_products/",

        blank=True,

        null=True,

    )

    image_url = models.URLField(

        blank=True,

        default="",

        max_length=1000,

    )

    # =====================================================
    # PRICING
    # =====================================================

    price = models.DecimalField(

        max_digits=12,

        decimal_places=2,

    )

    old_price = models.DecimalField(

        max_digits=12,

        decimal_places=2,

        null=True,

        blank=True,

    )

    estimated_profit = models.DecimalField(

        max_digits=12,

        decimal_places=2,

        default=Decimal("0.00"),

    )

    estimated_shipping_fee = models.DecimalField(

        max_digits=12,

        decimal_places=2,

        default=Decimal("0.00"),

    )

    estimated_processing_fee = models.DecimalField(

        max_digits=12,

        decimal_places=2,

        default=Decimal("0.00"),

    )

    # =====================================================
    # RATINGS
    # =====================================================

    rating = models.DecimalField(

        max_digits=3,

        decimal_places=1,

        default=0.0,

    )

    rating_count = models.PositiveIntegerField(
        default=0
    )

    # =====================================================
    # STOCK
    # =====================================================

    warehouse_stock = models.PositiveIntegerField(
        default=0
    )

    import_count = models.PositiveIntegerField(
        default=0
    )

    order_count = models.PositiveIntegerField(
        default=0
    )

    # =====================================================
    # STATUS
    # =====================================================

    is_active = models.BooleanField(
        default=True
    )

    is_featured = models.BooleanField(
        default=False
    )

    admin_note = models.TextField(
        blank=True
    )

    # =====================================================
    # ADMIN
    # =====================================================

    created_by = models.ForeignKey(

        settings.AUTH_USER_MODEL,

        on_delete=models.SET_NULL,

        null=True,

        blank=True,

        related_name="created_warehouse_products",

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

    class Meta:

        ordering = ["-created_at"]

        indexes = [

            models.Index(fields=["created_at"]),

            models.Index(fields=["is_active"]),

            models.Index(fields=["is_featured"]),

        ]

    # =====================================================
    # HELPERS
    # =====================================================

    @property
    def display_image(self):

        if self.image:
            return self.image.url

        if self.image_url:
            return self.image_url

        return None

    @property
    def in_stock(self):

        return self.warehouse_stock > 0

    @property
    def remaining_stock(self):

        remaining = self.warehouse_stock - self.order_count

        return max(remaining, 0)

    # =====================================================
    # SAVE
    # =====================================================

    def save(self, *args, **kwargs):

        if not self.slug:

            english_name = self.safe_translation_getter(
                "name",
                language_code="en",
            )

            if english_name:

                base_slug = slugify(english_name)

                slug = base_slug

                counter = 1

                while WarehouseProduct.objects.exclude(
                    pk=self.pk
                ).filter(
                    slug=slug
                ).exists():

                    slug = f"{base_slug}-{counter}"

                    counter += 1

                self.slug = slug

        super().save(*args, **kwargs)

    # =====================================================
    # STRING
    # =====================================================

    def __str__(self):

        return (

            self.safe_translation_getter(
                "name",
                any_language=True,
            )

            or "Unnamed Product"

        )


# =========================================================
# STORE PRODUCT
# =========================================================

class StoreProduct(models.Model):

    # =====================================================
    # IMPORT STATUS
    # =====================================================

    STATUS_PENDING_REVIEW = (
        "pending_review"
    )

    STATUS_APPROVED = (
        "approved"
    )

    STATUS_ORDER_CREATED = (
        "order_created"
    )

    STATUS_AWAITING_PAYMENT = (
        "awaiting_payment"
    )

    STATUS_PAID = (
        "paid"
    )

    STATUS_PROCESSING = (
        "processing"
    )

    STATUS_PURCHASED = (
        "purchased"
    )

    STATUS_SHIPPED = (
        "shipped"
    )

    STATUS_COMPLETED = (
        "completed"
    )

    STATUS_CANCELLED = (
        "cancelled"
    )

    STATUS_REJECTED = (
        "rejected"
    )

    STATUS_CHOICES = [

        (
            STATUS_PENDING_REVIEW,
            "Pending Review"
        ),

        (
            STATUS_APPROVED,
            "Approved"
        ),

        (
            STATUS_ORDER_CREATED,
            "Order Created"
        ),

        (
            STATUS_AWAITING_PAYMENT,
            "Awaiting Payment"
        ),

        (
            STATUS_PAID,
            "Paid"
        ),

        (
            STATUS_PROCESSING,
            "Processing"
        ),

        (
            STATUS_PURCHASED,
            "Purchased"
        ),

        (
            STATUS_SHIPPED,
            "Shipped"
        ),

        (
            STATUS_COMPLETED,
            "Completed"
        ),

        (
            STATUS_CANCELLED,
            "Cancelled"
        ),

        (
            STATUS_REJECTED,
            "Rejected"
        ),

    ]

    def save(self, *args, **kwargs):
        self.customer_price = (
            self.price
            )
        super().save(*args, **kwargs)

    # =====================================================
    # RELATIONSHIPS
    # =====================================================

    store = models.ForeignKey(

        Store,

        on_delete=models.CASCADE,

        related_name="store_products",

    )

    warehouse_product = models.ForeignKey(

        WarehouseProduct,

        on_delete=models.PROTECT,

        related_name="imported_by_stores",

    )

    # =====================================================
    # STAFF OWNER
    # =====================================================

    assigned_staff = models.ForeignKey(

        settings.AUTH_USER_MODEL,

        on_delete=models.SET_NULL,

        null=True,

        blank=True,

        related_name="managed_store_products",

    )

    # =====================================================
    # SNAPSHOT
    # =====================================================

    name = models.CharField(
        max_length=150
    )

    description = models.TextField(
        blank=True
    )

    image = models.ImageField(

        upload_to="store_products/",

        blank=True,

        null=True

    )

    category = models.ForeignKey(

        WarehouseCategory,

        on_delete=models.SET_NULL,

        null=True,

        blank=True,

        related_name="store_products",

    )

    # =====================================================
    # PRICING
    # =====================================================

    price = models.DecimalField(

        max_digits=12,

        decimal_places=2

    )

    old_price = models.DecimalField(

        max_digits=12,

        decimal_places=2,

        null=True,

        blank=True,

    )

    admin_price = models.DecimalField(

        max_digits=12,

        decimal_places=2,

        default=Decimal("0.00")

    )

    estimated_profit = models.DecimalField(

        max_digits=12,

        decimal_places=2,

        default=Decimal("0.00")

    )
    customer_price = models.DecimalField(

    max_digits=12,

    decimal_places=2,

    default=Decimal("0.00")
    )

    # =====================================================
    # PRODUCT STATS
    # =====================================================

    rating = models.DecimalField(

        max_digits=3,

        decimal_places=1,

        default=0.0

    )

    rating_count = models.PositiveIntegerField(
        default=0
    )

    stock = models.PositiveIntegerField(
        default=0
    )

    sales_count = models.PositiveIntegerField(
        default=0
    )

    # =====================================================
    # IMPORT WORKFLOW
    # =====================================================

    status = models.CharField(

        max_length=30,

        choices=STATUS_CHOICES,

        default=STATUS_PENDING_REVIEW,

    )

    is_active = models.BooleanField(
        default=True
    )

    is_admin_locked = models.BooleanField(
        default=False
    )

    is_order_created = models.BooleanField(
        default=False
    )

    is_paid = models.BooleanField(
        default=False
    )

    admin_note = models.TextField(
        blank=True
    )

    rejection_reason = models.TextField(
        blank=True
    )

    # =====================================================
    # ORDER TRACKING
    # =====================================================

    ordered_at = models.DateTimeField(
        null=True,
        blank=True
    )

    paid_at = models.DateTimeField(
        null=True,
        blank=True
    )

    processed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    # =====================================================
    # TIMESTAMPS
    # =====================================================

    imported_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        unique_together = (
            "store",
            "warehouse_product"
        )

        ordering = ["-imported_at"]

        indexes = [

            models.Index(fields=["status"]),

            models.Index(fields=["imported_at"]),

            models.Index(fields=["is_paid"]),

            models.Index(fields=["is_order_created"]),

        ]

    def __str__(self):

        return (
            f"{self.store.name} - "
            f"{self.name}"
        )

    @property
    def in_stock(self):

        return self.stock > 0

    @property
    def is_available(self):

        return (

            self.is_active

            and

            self.status not in [

                self.STATUS_CANCELLED,

                self.STATUS_REJECTED,

            ]

        )

    # =====================================================
    # MARK ORDER CREATED
    # =====================================================

    def mark_order_created(self):

        self.status = (
            self.STATUS_ORDER_CREATED
        )

        self.is_order_created = True

        self.ordered_at = timezone.now()

        self.save()

    # =====================================================
    # MARK PAID
    # =====================================================

    def mark_paid(self):

        self.status = (
            self.STATUS_PAID
        )

        self.is_paid = True

        self.paid_at = timezone.now()

        self.save()

    # =====================================================
    # MARK COMPLETED
    # =====================================================

    def mark_completed(self):

        self.status = (
            self.STATUS_COMPLETED
        )

        self.completed_at = timezone.now()

        self.save()