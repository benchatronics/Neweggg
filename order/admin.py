# =========================================================
# ADMIN
# order/admin.py
# =========================================================

from django.contrib import admin

from order.models import (

    Order,

    OrderItem,

    OrderPayment,

    OrderReceipt,

    OrderTimeline,

    PurchasePINSession,

)


# =========================================================
# ORDER ITEM INLINE
# =========================================================

class OrderItemInline(
    admin.TabularInline
):

    model = OrderItem

    extra = 0

    readonly_fields = [

        'product_name',

        'product_image',

        'product_description',

        'product_category',

        'size',

        'color',

        'quantity',

        'unit_price',

        'purchase_price',

        'profit_per_unit',

        'total_price',

        'total_purchase_amount',

        'total_profit',

        'created_at',

    ]

    can_delete = False


# =========================================================
# ORDER TIMELINE INLINE
# =========================================================

class OrderTimelineInline(
    admin.TabularInline
):

    model = OrderTimeline

    extra = 0

    readonly_fields = [

        'status',

        'note',

        'created_by',

        'created_at',

    ]

    can_delete = False


# =========================================================
# ORDER PAYMENT INLINE
# =========================================================

class OrderPaymentInline(
    admin.StackedInline
):

    model = OrderPayment

    extra = 0

    can_delete = False

    readonly_fields = [

        'payment_method',

        'status',

        'amount',

        'reference',

        'paid_at',

        'created_at',

    ]


# =========================================================
# ORDER RECEIPT INLINE
# =========================================================

class OrderReceiptInline(
    admin.StackedInline
):

    model = OrderReceipt

    extra = 0

    can_delete = False

    readonly_fields = [

        'receipt_number',

        'pdf',

        'generated_at',

    ]


# =========================================================
# PURCHASE PIN SESSION INLINE
# =========================================================

class PurchasePINSessionInline(
    admin.StackedInline
):

    model = PurchasePINSession

    extra = 0

    can_delete = False

    readonly_fields = [

        'is_verified',

        'verified_at',

        'failed_attempts',

        'is_locked',

        'created_at',

    ]


# =========================================================
# ORDER ADMIN
# =========================================================

@admin.register(Order)
class OrderAdmin(
    admin.ModelAdmin
):

    # =====================================================
    # LIST DISPLAY
    # =====================================================

    list_display = [

        'order_number',

        'user',

        'assigned_staff',

        'created_by',

        'order_source',

        'store',

        'status',

        'payment_status',

        'payment_method',

        'buyer_paid',

        'profit',

        'is_paid',

        'is_customer_notified',

        'created_at',

    ]

    # =====================================================
    # FILTERS
    # =====================================================

    list_filter = [

        'status',

        'payment_status',

        'payment_method',

        'order_source',

        'is_paid',

        'is_completed',

        'is_cancelled',

        'is_customer_notified',

        'created_at',

    ]

    # =====================================================
    # SEARCH
    # =====================================================

    search_fields = [

        'order_number',

        'customer_name',

        'customer_email',

        'customer_phone',

        'user__email',

        'assigned_staff__email',

        'created_by__email',

    ]

    # =====================================================
    # READONLY
    # =====================================================

    readonly_fields = [

        'id',

        'order_number',

        'buyer_paid',

        'purchase_amount',

        'profit',

        'subtotal',

        'tax',

        'shipping_fee',

        'total_charge',

        'wallet_transaction',

        'is_customer_notified',

        'customer_notified_at',

        'created_at',

        'updated_at',

        'purchased_at',

        'completed_at',

    ]

    # =====================================================
    # FIELDSETS
    # =====================================================

    fieldsets = (

        (

            'Order Information',

            {

                'fields': (

                    'id',

                    'order_number',

                    'status',

                    'payment_status',

                    'payment_method',

                    'order_source',

                )

            }

        ),

        (

            'Customer',

            {

                'fields': (

                    'user',

                    'customer_name',

                    'customer_email',

                    'customer_phone',

                )

            }

        ),

        (

            'Staff Management',

            {

                'fields': (

                    'created_by',

                    'assigned_staff',

                    'is_customer_notified',

                    'customer_notified_at',

                )

            }

        ),

        (

            'Store',

            {

                'fields': (

                    'store',

                )

            }

        ),

        (

            'Shipping',

            {

                'fields': (

                    'shipping_address',

                    'shipping_city',

                    'shipping_state',

                    'shipping_country',

                    'shipping_postal_code',

                )

            }

        ),

        (

            'Money',

            {

                'fields': (

                    'subtotal',

                    'tax',

                    'shipping_fee',

                    'total_charge',

                    'buyer_paid',

                    'purchase_amount',

                    'profit',

                )

            }

        ),

        (

            'Wallet Transaction',

            {

                'fields': (

                    'wallet_transaction',

                )

            }

        ),

        (

            'Flags',

            {

                'fields': (

                    'is_paid',

                    'is_processed',

                    'is_purchased',

                    'is_completed',

                    'is_cancelled',

                )

            }

        ),

        (

            'Notes',

            {

                'fields': (

                    'admin_note',

                )

            }

        ),

        (

            'Dates',

            {

                'fields': (

                    'created_at',

                    'updated_at',

                    'purchased_at',

                    'completed_at',

                )

            }

        ),

    )

    # =====================================================
    # INLINES
    # =====================================================

    inlines = [

        OrderItemInline,

        OrderTimelineInline,

        OrderPaymentInline,

        OrderReceiptInline,

        PurchasePINSessionInline,

    ]

    # =====================================================
    # ORDERING
    # =====================================================

    ordering = [

        '-created_at',

    ]

    # =====================================================
    # QUERYSET RESTRICTIONS
    # =====================================================

    def get_queryset(
        self,
        request
    ):

        queryset = super().get_queryset(
            request
        )

        # =================================================
        # SUPER ADMIN
        # =================================================

        if request.user.is_superuser:

            return queryset

        # =================================================
        # STAFF
        # =================================================

        if request.user.is_staff:

            return queryset.filter(
                assigned_staff=request.user
            )

        return queryset.none()

    # =====================================================
    # AUTO CREATED BY
    # =====================================================

    def save_model(
        self,
        request,
        obj,
        form,
        change
    ):

        if not obj.created_by:

            obj.created_by = request.user

        if (

            request.user.is_staff

            and

            not request.user.is_superuser

            and

            not obj.assigned_staff

        ):

            obj.assigned_staff = (
                request.user
            )

        super().save_model(

            request,

            obj,

            form,

            change

        )


# =========================================================
# ORDER ITEM ADMIN
# =========================================================

@admin.register(OrderItem)
class OrderItemAdmin(
    admin.ModelAdmin
):

    list_display = [

        'product_name',

        'order',

        'quantity',

        'unit_price',

        'purchase_price',

        'total_price',

        'total_profit',

        'created_at',

    ]

    search_fields = [

        'product_name',

        'order__order_number',

    ]

    readonly_fields = [

        'total_price',

        'total_purchase_amount',

        'total_profit',

        'profit_per_unit',

        'created_at',

    ]

    ordering = [

        '-created_at',

    ]


# =========================================================
# ORDER PAYMENT ADMIN
# =========================================================

@admin.register(OrderPayment)
class OrderPaymentAdmin(
    admin.ModelAdmin
):

    list_display = [

        'order',

        'payment_method',

        'status',

        'amount',

        'reference',

        'paid_at',

        'created_at',

    ]

    list_filter = [

        'payment_method',

        'status',

    ]

    search_fields = [

        'order__order_number',

        'reference',

    ]

    readonly_fields = [

        'paid_at',

        'created_at',

    ]

    ordering = [

        '-created_at',

    ]


# =========================================================
# ORDER RECEIPT ADMIN
# =========================================================

@admin.register(OrderReceipt)
class OrderReceiptAdmin(
    admin.ModelAdmin
):

    list_display = [

        'receipt_number',

        'order',

        'generated_at',

    ]

    search_fields = [

        'receipt_number',

        'order__order_number',

    ]

    readonly_fields = [

        'generated_at',

    ]

    ordering = [

        '-generated_at',

    ]


# =========================================================
# PURCHASE PIN SESSION ADMIN
# =========================================================

@admin.register(PurchasePINSession)
class PurchasePINSessionAdmin(
    admin.ModelAdmin
):

    list_display = [

        'user',

        'order',

        'is_verified',

        'failed_attempts',

        'is_locked',

        'created_at',

    ]

    list_filter = [

        'is_verified',

        'is_locked',

    ]

    search_fields = [

        'user__email',

        'order__order_number',

    ]

    readonly_fields = [

        'verified_at',

        'created_at',

    ]

    ordering = [

        '-created_at',

    ]


# =========================================================
# ORDER TIMELINE ADMIN
# =========================================================

@admin.register(OrderTimeline)
class OrderTimelineAdmin(
    admin.ModelAdmin
):

    list_display = [

        'order',

        'status',

        'created_by',

        'created_at',

    ]

    list_filter = [

        'status',

    ]

    search_fields = [

        'order__order_number',

        'status',

    ]

    readonly_fields = [

        'created_at',

    ]

    ordering = [

        '-created_at',

    ]