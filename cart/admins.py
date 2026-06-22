# =========================================================
# CART ADMIN
# cart/admin.py
# =========================================================

from django.contrib import admin

from cart.models import (
    Cart,
    CartItem,
    SavedItem,
)


# =========================================================
# CART ITEM INLINE
# =========================================================

class CartItemInline(
    admin.TabularInline
):

    model = CartItem

    extra = 0

    readonly_fields = [

        'store_product',

        'quantity',

        'size',

        'color',

        'total_price',

        'added_at',

        'updated_at',

    ]

    can_delete = False


# =========================================================
# CART ADMIN
# =========================================================

@admin.register(Cart)
class CartAdmin(
    admin.ModelAdmin
):

    # =====================================================
    # LIST DISPLAY
    # =====================================================

    list_display = [

        'user',

        'assigned_staff',

        'created_by',

        'cart_source',

        'store',

        'status',

        "total_staff_cost",
        "total_profit",
        "customer_total",

        'total_quantity',

        'total_items',

        'is_customer_notified',

        'is_active',

        'updated_at',

    ]

    # =====================================================
    # FILTERS
    # =====================================================

    list_filter = [

        'status',

        'cart_source',

        'is_active',

        'is_customer_notified',

        'created_at',

    ]

    # =====================================================
    # SEARCH
    # =====================================================

    search_fields = [

        'user__username',

        'user__email',

        'assigned_staff__email',

        'created_by__email',

        'store__name',

    ]

    # =====================================================
    # READONLY
    # =====================================================

    readonly_fields = [

        "total_staff_cost",
        "total_profit",
        "customer_total",

        'total_quantity',

        'total_items',

        'is_customer_notified',

        'customer_notified_at',

        'checked_out_at',

        'created_at',

        'updated_at',

    ]

    # =====================================================
    # FIELDSETS
    # =====================================================

    fieldsets = (

        (

            'Customer',

            {

                'fields': (

                    'user',

                )

            }

        ),

        (

            'Staff Management',

            {

                'fields': (

                    'created_by',

                    'assigned_staff',

                    'cart_source',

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

            'Cart Status',

            {

                'fields': (

                    'status',

                    'is_active',

                )

            }

        ),

        (

            'Customer Notification',

            {

                'fields': (

                    'is_customer_notified',

                    'customer_notified_at',

                )

            }

        ),

        (

            'Totals',

            {

                'fields': (

                    "total_staff_cost",
                    "total_profit",
                    "customer_total",

                    'total_quantity',

                    'total_items',

                )

            }

        ),

        (

            'Checkout',

            {

                'fields': (

                    'checked_out_at',

                )

            }

        ),

        (

            'Dates',

            {

                'fields': (

                    'created_at',

                    'updated_at',

                )

            }

        ),

    )

    # =====================================================
    # INLINES
    # =====================================================

    inlines = [
        CartItemInline
    ]

    # =====================================================
    # ORDERING
    # =====================================================

    ordering = [

        '-updated_at',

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
        # SUPERUSER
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
    # AUTO ASSIGN STAFF
    # =====================================================

    def save_model(

        self,

        request,

        obj,

        form,

        change

    ):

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

        if not obj.created_by:

            obj.created_by = (
                request.user
            )

        super().save_model(

            request,

            obj,

            form,

            change

        )


# =========================================================
# CART ITEM ADMIN
# =========================================================

@admin.register(CartItem)
class CartItemAdmin(
    admin.ModelAdmin
):

    list_display = [

        'cart',

        'store_product',

        'quantity',

        'size',

        'color',

        'total_price',

        'added_at',

    ]

    list_filter = [

        'added_at',

    ]

    search_fields = [

        'store_product__name',

        'cart__user__username',

        'cart__user__email',

    ]

    readonly_fields = [

        'total_price',

        'added_at',

        'updated_at',

    ]

    ordering = [

        '-added_at',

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

        if request.user.is_superuser:

            return queryset

        if request.user.is_staff:

            return queryset.filter(
                cart__assigned_staff=request.user
            )

        return queryset.none()


# =========================================================
# SAVED ITEM ADMIN
# =========================================================

@admin.register(SavedItem)
class SavedItemAdmin(
    admin.ModelAdmin
):

    list_display = [

        'user',

        'store_product',

        'created_at',

    ]

    list_filter = [

        'created_at',

    ]

    search_fields = [

        'user__username',

        'user__email',

        'store_product__name',

    ]

    readonly_fields = [

        'created_at',

    ]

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

        if request.user.is_superuser:

            return queryset

        if request.user.is_staff:

            return queryset.filter(

                user__customer_profile__assigned_staff=request.user

            )

        return queryset.none()