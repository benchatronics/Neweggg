# =========================================================
# CART ADMIN
# cart/admin.py
# =========================================================
from notifications  import models
from django.contrib import admin

from cart.models import (
    Cart,
    CartItem,
    SavedItem,
)
from django.utils import timezone
from wallet.models import Wallet
from notifications.services import create_notification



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
class CartAdmin(admin.ModelAdmin):

    list_display = [

        "id",

        "user",

        "assigned_staff",

        "store",

        "cart_stage",

        "status",

        "total_staff_cost",

        "customer_total",

        "total_profit",

        "staff_paid",

        "customer_paid",

        "is_customer_notified",

        "completed",

        "is_active",

    ]

    list_filter = [

        "status",

        "cart_source",

        "assigned_staff",

        "is_customer_notified",

        "is_active",

        "created_at",

        "staff_paid_at",

        "customer_paid_at",

        "completed_at",

    ]

    search_fields = [

        "id",

        "user__username",

        "user__email",

        "assigned_staff__username",

        "assigned_staff__email",

        "store__name",

    ]

    readonly_fields = [

        "total_staff_cost",

        "customer_total",

        "total_profit",

        "total_quantity",

        "total_items",

        "checked_out_at",

        "staff_paid_at",

        "customer_paid_at",

        "completed_at",

        "customer_notified_at",

        "created_at",

        "updated_at",

    ]

    fieldsets = (

        (
            "Customer Information",
            {
                "fields": (

                    "user",

                    "shipping_address",

                )
            }
        ),

        (
            "Staff Information",
            {
                "fields": (

                    "assigned_staff",

                    "created_by",

                    "cart_source",

                )
            }
        ),

        (
            "Store Information",
            {
                "fields": (

                    "store",

                )
            }
        ),

        (
            "Workflow Status",
            {
                "fields": (

                    "status",

                    "is_active",

                )
            }
        ),

        (
            "Financial Breakdown",
            {
                "fields": (

                    "total_staff_cost",

                    "customer_total",

                    "total_profit",

                    "total_quantity",

                    "total_items",

                )
            }
        ),

        (
            "Staff Purchase",
            {
                "fields": (

                    "staff_paid_at",

                )
            }
        ),

        (
            "Customer Payment",
            {
                "fields": (

                    "customer_paid_at",

                )
            }
        ),

        (
            "Customer Notification",
            {
                "fields": (

                    "is_customer_notified",

                    "customer_notified_at",

                )
            }
        ),

        (
            "Order Completion",
            {
                "fields": (

                    "completed_at",

                )
            }
        ),

        (
            "Checkout Information",
            {
                "fields": (

                    "checked_out_at",

                )
            }
        ),

        (
            "System Dates",
            {
                "fields": (

                    "created_at",

                    "updated_at",

                )
            }
        ),

    )

    inlines = [
        CartItemInline
    ]

    ordering = [
        "-created_at"
    ]

    date_hierarchy = "created_at"

    list_per_page = 50

    actions = [

        "approve_selected_orders",

        "mark_completed",

        "mark_waiting_approval",

        "mark_customer_notified",

    ]

    def staff_paid(self, obj):
        return bool(obj.staff_paid_at)

    staff_paid.boolean = True
    staff_paid.short_description = "Staff Paid"

    def customer_paid(self, obj):
        return bool(obj.customer_paid_at)

    customer_paid.boolean = True
    customer_paid.short_description = "Customer Paid"

    def completed(self, obj):
        return bool(obj.completed_at)

    completed.boolean = True
    completed.short_description = "Completed"

    def cart_stage(self, obj):

        if obj.status == "active":
            return "Cart Created"

        if obj.status == "staff_paid":
            return "Staff Purchased"

        if obj.status == "customer_notified":
            return "Waiting Customer Payment"

        if obj.status == "waiting_approval":
            return "Awaiting Admin Approval"

        if obj.status == "completed":
            return "Completed"

        return obj.status

    cart_stage.short_description = "Stage"

    def approve_selected_orders(
        self,
        request,
        queryset
    ):

        from django.utils import timezone

        from wallet.models import Wallet

        from notifications.services import (
            create_notification,
        )

        approved = 0

        for cart in queryset:

            if cart.status != "waiting_approval":
                continue

            customer_wallet = (
                Wallet.objects.get(
                    user=cart.user
                )
            )

            staff_wallet = (
                Wallet.objects.get(
                    user=cart.assigned_staff
                )
            )

            customer_wallet.balance_usd += (

                cart.total_staff_cost

                +

                cart.total_profit

            )

            customer_wallet.total_profit += (
                cart.total_profit
            )

            customer_wallet.save()

            staff_wallet.balance_usd += (

                cart.total_staff_cost

                +

                cart.total_profit

            )

            staff_wallet.total_profit += (
                cart.total_profit
            )

            staff_wallet.save()

            cart.status = "completed"

            cart.completed_at = (
                timezone.now()
            )

            cart.is_active = False

            cart.save(

                update_fields=[

                    "status",

                    "completed_at",

                    "is_active",

                ]

            )

            create_notification(

                user=cart.user,

                notification_type="order",

                title="Order Approved",

                message=(
                    f"Your order "
                    f"has been approved."
                ),

                send_email=True,

            )

            create_notification(

                user=cart.assigned_staff,

                notification_type="wallet",

                title="Order Approved",

                message=(
                    f"Order "
                    f"{cart.id} "
                    f"has been approved."
                ),

                send_email=True,

            )

            approved += 1

        self.message_user(

            request,

            f"{approved} order(s) approved successfully."

        )

    approve_selected_orders.short_description = (
        "Approve selected paid orders"
    )

    def mark_completed(
        self,
        request,
        queryset
    ):

        queryset.update(
            status="completed"
        )

    mark_completed.short_description = (
        "Mark selected carts as completed"
    )

    def mark_waiting_approval(
        self,
        request,
        queryset
    ):

        queryset.update(
            status="waiting_approval"
        )

    mark_waiting_approval.short_description = (
        "Mark selected carts as waiting approval"
    )

    def mark_customer_notified(
        self,
        request,
        queryset
    ):

        queryset.update(
            status="customer_notified"
        )

    mark_customer_notified.short_description = (
        "Mark selected carts as customer notified"
    )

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
                assigned_staff=request.user
            )

        return queryset.none()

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