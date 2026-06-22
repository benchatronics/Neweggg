#orders/views.py

from django.contrib import messages

from django.contrib.auth.decorators import login_required

from django.db import transaction

from accounts.models import CustomerAddress

from django.contrib.auth.decorators import login_required

from django.shortcuts import (
    render,
    redirect,
    get_object_or_404,
)

from wallet.models import Transaction

from django.contrib import messages

from cart.models import Cart


from django.shortcuts import (

    render,

    redirect,

    get_object_or_404,

)

from orders.forms import CustomerAddressForm

from accounts.models import CustomerAddress
from django.utils import timezone

from cart.models import Cart

from wallet.models import Wallet

from notifications.services import (
    create_notification
)



@login_required
def add_address_view(
    request,
    cart_id
):

    cart = get_object_or_404(

        Cart,

        id=cart_id,

        user=request.user,

    )

    if request.method == "POST":

        address = CustomerAddress.objects.create(

            user=request.user,

            full_name=request.POST.get(
                "full_name"
            ),

            phone=request.POST.get(
                "phone"
            ),

            country=request.POST.get(
                "country"
            ),

            state=request.POST.get(
                "state"
            ),

            city=request.POST.get(
                "city"
            ),

            address_line_1=request.POST.get(
                "address_line_1"
            ),

            address_line_2=request.POST.get(
                "address_line_2"
            ),

            postal_code=request.POST.get(
                "postal_code"
            ),

        )

        cart.shipping_address = address

        cart.save(

            update_fields=[

                "shipping_address",

            ]

        )

        messages.success(

            request,

            "Address added successfully."

        )

        # RETURN TO PAYMENT PAGE

        return redirect(

            "orders:payment",

            cart.id,

        )

    context = {

        "cart": cart,

    }

    return render(

        request,

        "orders/address_add.html",

        context,

    )

@login_required
def address_list_view(
    request,
    cart_id
):

    cart = get_object_or_404(

        Cart,

        id=cart_id,

        user=request.user,

    )

    addresses = (

        CustomerAddress.objects

        .filter(
            user=request.user
        )

        .order_by(
            "-is_default"
        )

    )

    context = {

        "cart": cart,

        "addresses": addresses,

    }

    return render(

        request,

        "orders/address_list.html",

        context,

    )

@login_required
def edit_address_view(
    request,
    cart_id,
    address_id
):

    cart = get_object_or_404(

        Cart,

        id=cart_id,

        user=request.user,

    )

    address = get_object_or_404(

        CustomerAddress,

        id=address_id,

        user=request.user,

    )

    if request.method == "POST":

        form = CustomerAddressForm(

            request.POST,

            instance=address,

        )

        if form.is_valid():

            form.save()

            return redirect(
                "orders:payment",
                cart.id,
                )

    else:

        form = CustomerAddressForm(

            instance=address

        )

    return render(

        request,

        "orders/address_form.html",

        {

            "cart": cart,

            "form": form,

            "address": address,

        }

    )



@login_required
def select_address_view(
    request,
    cart_id,
    address_id
):

    cart = get_object_or_404(

        Cart,

        id=cart_id,

        user=request.user,

    )

    address = get_object_or_404(

        CustomerAddress,

        id=address_id,

        user=request.user,

    )

    cart.shipping_address = address

    cart.save(

        update_fields=[

            "shipping_address"

        ]

    )

    return redirect(
    "orders:payment",
    cart.id,
    )

@login_required
def delete_address_view(
    request,
    cart_id,
    address_id
):

    cart = get_object_or_404(

        Cart,

        id=cart_id,

        user=request.user,

    )

    address = get_object_or_404(

        CustomerAddress,

        id=address_id,

        user=request.user,

    )

    if cart.shipping_address_id == address.id:

        cart.shipping_address = None

        cart.save(

            update_fields=[

                "shipping_address"

            ]

        )

    address.delete()

    messages.success(

        request,

        "Address deleted successfully."

    )

    return redirect(

        "orders:address-list",

        cart.id,

    )






# =========================================================
# ORDER LIST
# =========================================================
# =========================================================
# ORDER LIST
# =========================================================
@login_required
def order_list_view(request):

    status_filter = request.GET.get(
        "status",
        "all"
    )

    # =====================================================
    # BASE QUERYSET
    # =====================================================

    if request.user.is_superuser:

        base_orders = Cart.objects.all()

    elif request.user.is_staff:

        base_orders = Cart.objects.filter(
            assigned_staff=request.user
        )

    else:

        base_orders = Cart.objects.filter(
            user=request.user
        )

    base_orders = (

        base_orders

        .select_related(
            "assigned_staff",
            "store",
        )

        .prefetch_related(
            "items",
        )

        .order_by(
            "-created_at"
        )

    )

    # =====================================================
    # COUNTS
    # =====================================================

    pending_orders = (

        base_orders.filter(

            status__in=[

                "active",

                "staff_paid",

                "customer_notified",

                "waiting_approval",

                "customer_paid",

            ]

        )

    )

    purchased_orders = (

        base_orders.filter(
            status="completed"
        )

    )

    # =====================================================
    # ACTIVE TAB FILTER
    # =====================================================

    if status_filter == "pending":

        orders = pending_orders

    elif status_filter == "purchased":

        orders = purchased_orders

    else:

        orders = base_orders

        status_filter = "all"

    # =====================================================
    # DEBUG
    # =====================================================

    print(
        "USER =>",
        request.user
    )

    print(
        "IS STAFF =>",
        request.user.is_staff
    )

    print(
        "IS SUPERUSER =>",
        request.user.is_superuser
    )

    print(
        "ALL COUNT =>",
        base_orders.count()
    )

    print(
        "PENDING COUNT =>",
        pending_orders.count()
    )

    print(
        "PURCHASED COUNT =>",
        purchased_orders.count()
    )

    # =====================================================
    # CONTEXT
    # =====================================================

    context = {

        "orders":
        orders,

        "all_count":
        base_orders.count(),

        "pending_count":
        pending_orders.count(),

        "purchased_count":
        purchased_orders.count(),

        "active_status":
        status_filter,

        "active_tab":
        "orders",

    }

    return render(

        request,

        "orders/order-list.html",

        context,

    )

# =========================================================
# ORDER PAYMENT
# =========================================================
"""
@login_required
def order_payment_view(
    request,
    cart_id
):

    cart = get_object_or_404(

        Cart.objects.select_related(

            "user",

            "assigned_staff",

            "shipping_address",

        ),

        id=cart_id,

        user=request.user,

    )

    # ==========================================
    # ADDRESS REQUIRED
    # ==========================================

    if not cart.shipping_address:

        messages.error(

            request,

            "Please add a delivery address."

        )

        return redirect(

            "orders:address-list",

            cart.id,

        )

    # ==========================================
    # VALID STATUS
    # ==========================================

    if cart.status != "customer_notified":

        messages.error(

            request,

            "This order cannot be paid."

        )

        return redirect(

            "orders:detail",

            cart.id,

        )

    # ==========================================
    # CART ITEMS
    # ==========================================

    cart_items = (

        cart.items

        .select_related(

            "store_product",

            "store_product__category",

        )

        .all()

    )

    # ==========================================
    # WALLET
    # ==========================================

    customer_wallet = get_object_or_404(

        Wallet,

        user=request.user,

    )

    # ==========================================
    # PAYMENT PIN
    # ==========================================

    withdrawal_pin = getattr(

        request.user,

        "withdrawal_pin",

        None,

    )

    has_pin = (

        withdrawal_pin is not None

        and

        bool(withdrawal_pin.pin_hash)

    )

    # ==========================================
    # CONTEXT
    # ==========================================

    context = {

        "cart": cart,

        "cart_items": cart_items,

        "wallet": customer_wallet,

        "has_pin": has_pin,

        "withdrawal_pin": withdrawal_pin,

    }

    return render(

        request,

        "orders/order_payment.html",

        context,

    )
"""

@login_required
def order_payment_view(
    request,
    cart_id
):

    queryset = Cart.objects.select_related(

        "user",

        "assigned_staff",

        "shipping_address",

    )

    # ==========================================
    # ACCESS CONTROL
    # ==========================================

    if request.user.is_superuser:

        cart = get_object_or_404(

            queryset,

            id=cart_id,

        )

    elif request.user.is_staff:

        cart = get_object_or_404(

            queryset,

            id=cart_id,

            assigned_staff=request.user,

        )

    else:

        cart = get_object_or_404(

            queryset,

            id=cart_id,

            user=request.user,

        )

    # ==========================================
    # ADDRESS REQUIRED
    # ==========================================

    if not cart.shipping_address:

        messages.error(

            request,

            "Please add a delivery address."

        )

        return redirect(

            "orders:address-list",

            cart.id,

        )

    # ==========================================
    # VALID STATUS
    # ==========================================

    if cart.status != "customer_notified":

        messages.error(

            request,

            "This order cannot be paid."

        )

        return redirect(

            "orders:detail",

            cart.id,

        )

    # ==========================================
    # CART ITEMS
    # ==========================================

    cart_items = (

        cart.items

        .select_related(

            "store_product",

            "store_product__category",

        )

        .all()

    )

    # ==========================================
    # WALLET
    # ==========================================

    customer_wallet = get_object_or_404(

        Wallet,

        user=cart.user,

    )

    # ==========================================
    # PAYMENT PIN
    # ==========================================

    withdrawal_pin = getattr(

        cart.user,

        "withdrawal_pin",

        None,

    )

    has_pin = (

        withdrawal_pin is not None

        and

        bool(withdrawal_pin.pin_hash)

    )

    # ==========================================
    # CONTEXT
    # ==========================================

    context = {

        "cart": cart,

        "cart_items": cart_items,

        "wallet": customer_wallet,

        "has_pin": has_pin,

        "withdrawal_pin": withdrawal_pin,

    }

    return render(

        request,

        "orders/order_payment.html",

        context,

    )

@login_required
@transaction.atomic
def customer_pay_cart_view(
    request,
    cart_id
):

    cart = get_object_or_404(
        Cart,
        id=cart_id,
        user=request.user,
    )

    if request.method != "POST":

        return redirect(
            "orders:payment",
            cart.id,
        )

    # ==========================================
    # VERIFY PAYMENT PIN
    # ==========================================

    pin = request.POST.get(
        "pin"
    )

    try:

        withdrawal_pin = (
            request.user.withdrawal_pin
        )

    except WithdrawalPIN.DoesNotExist:

        messages.error(
            request,
            "Please set a payment PIN."
        )

        return redirect(
            "wallet:set_withdrawal_pin"
        )

    if not pin:

        messages.error(
            request,
            "PIN is required."
        )

        return redirect(
            "orders:payment",
            cart.id,
        )

    if not withdrawal_pin.verify_pin(pin):

        messages.error(
            request,
            "Invalid PIN."
        )

        return redirect(
            "orders:payment",
            cart.id,
        )

    if not cart.shipping_address:

        messages.error(
            request,
            "Please add a delivery address."
        )

        return redirect(
            "orders:address-list",
            cart.id,
        )

    if cart.status != "customer_notified":

        messages.error(
            request,
            "This order cannot be paid."
        )

        return redirect(
            "orders:detail",
            cart.id,
        )

    if not cart.assigned_staff:

        messages.error(
            request,
            "No staff is assigned to this order."
        )

        return redirect(
            "orders:detail",
            cart.id,
        )

    customer_wallet = (
        Wallet.objects
        .select_for_update()
        .get(
            user=request.user
        )
    )

    if (
        customer_wallet.available_balance
        <
        cart.customer_total
    ):

        messages.error(
            request,
            "Insufficient wallet balance."
        )

        return redirect(
            "orders:payment",
            cart.id,
        )

    # ==========================================
    # CUSTOMER PAYS
    # ==========================================

    customer_wallet.balance_usd -= (
        cart.customer_total
    )

    customer_wallet.save()

    #create trasaction history
    Transaction.objects.create(
        user=request.user,
        transaction_type="customer_payment",
        status="completed",
        crypto_type="USDT",
        display_currency="USD",
        display_amount=cart.customer_total,
        amount_usd=cart.customer_total,
        crypto_amount=0,
        exchange_rate=1,
        wallet_address="ORDER",
        note=f"Payment for Order #{cart.id}",
        )

    # ==========================================
    # WAITING FOR ADMIN APPROVAL
    # ==========================================

    cart.status = "waiting_approval"

    cart.customer_paid_at = timezone.now()

    cart.save(
        update_fields=[
            "status",
            "customer_paid_at",
        ]
    )

    # ==========================================
    # CUSTOMER NOTIFICATION
    # ==========================================

    create_notification(
        user=cart.user,
        notification_type="order",
        title="Payment Submitted",
        message=(
            f"Your payment of "
            f"${cart.customer_total} "
            f"has been received and is "
            f"awaiting admin approval."
        ),
        send_email=True,
    )

    # ==========================================
    # STAFF NOTIFICATION
    # ==========================================

    create_notification(
        user=cart.assigned_staff,
        notification_type="order",
        title="Customer Paid",
        message=(
            f"{cart.user.username} "
            f"has completed payment. "
            f"The order is awaiting "
            f"admin approval."
        ),
        send_email=True,
    )

    messages.success(
        request,
        "Payment submitted successfully and is awaiting approval."
    )

    return redirect(
        "orders:success",
        cart.id,
    )


@login_required
def order_detail_view(
    request,
    cart_id
):

    queryset = Cart.objects.select_related(

        "user",

        "shipping_address",

        "store",

        "assigned_staff",

    )

    # =====================================
    # SUPERUSER
    # =====================================

    if request.user.is_superuser:

        cart = get_object_or_404(

            queryset,

            id=cart_id,

        )

    # =====================================
    # STAFF
    # =====================================

    elif request.user.is_staff:

        cart = get_object_or_404(

            queryset,

            id=cart_id,

            assigned_staff=request.user,

        )

    # =====================================
    # CUSTOMER
    # =====================================

    else:

        cart = get_object_or_404(

            queryset,

            id=cart_id,

            user=request.user,

        )

    cart_items = (

        cart.items

        .select_related(

            "store_product",

            "store_product__category",

        )

        .all()

    )

    context = {

        "cart": cart,

        "cart_items": cart_items,

    }

    return render(

        request,

        "orders/order_detail.html",

        context,

    )

"""
@login_required
def order_detail_view(
    request,
    cart_id
):

    cart = get_object_or_404(

        Cart.objects.select_related(

            "user",

            "shipping_address",

            "store",

            "assigned_staff",

        ),

        id=cart_id,

        user=request.user,

    )

    cart_items = (

        cart.items

        .select_related(

            "store_product",

            "store_product__category",

        )

        .all()

    )

    context = {

        "cart": cart,

        "cart_items": cart_items,

    }

    return render(

        request,

        "orders/order_detail.html",

        context,

    )
"""

"""

@login_required
def order_success_view(
    request,
    cart_id
):

    cart = get_object_or_404(

        Cart.objects.select_related(

            "user",
            "shipping_address",
            "assigned_staff",
            "store",

        ),

        id=cart_id,

        user=request.user,

    )

    cart_items = (

        cart.items

        .select_related(

            "store_product",
            "store_product__category",

        )

        .all()

    )

    context = {

        "cart": cart,

        "cart_items": cart_items,

    }

    return render(

        request,

        "orders/order_success.html",

        context,

    )

"""

@login_required
def order_success_view(
    request,
    cart_id
):

    queryset = Cart.objects.select_related(

        "user",
        "shipping_address",
        "assigned_staff",
        "store",

    )

    # ==========================================
    # ACCESS CONTROL
    # ==========================================

    if request.user.is_superuser:

        cart = get_object_or_404(
            queryset,
            id=cart_id,
        )

    elif request.user.is_staff:

        cart = get_object_or_404(
            queryset,
            id=cart_id,
            assigned_staff=request.user,
        )

    else:

        cart = get_object_or_404(
            queryset,
            id=cart_id,
            user=request.user,
        )

    # ==========================================
    # CART ITEMS
    # ==========================================

    cart_items = (

        cart.items

        .select_related(

            "store_product",
            "store_product__category",

        )

        .all()

    )

    # ==========================================
    # CONTEXT
    # ==========================================

    context = {

        "cart": cart,
        "cart_items": cart_items,

    }

    return render(

        request,

        "orders/order_success.html",

        context,

    )

#customer add address

@login_required
def add_customer_address_view(
    request,
    cart_id
):

    cart = get_object_or_404(

        Cart,

        id=cart_id,

        assigned_staff=request.user,

    )

    if request.method == "POST":

        address = CustomerAddress.objects.create(

            user=cart.user,

            full_name=request.POST.get(
                "full_name"
            ),

            phone=request.POST.get(
                "phone"
            ),

            country=request.POST.get(
                "country"
            ),

            state=request.POST.get(
                "state"
            ),

            city=request.POST.get(
                "city"
            ),

            address_line_1=request.POST.get(
                "address_line_1"
            ),

            address_line_2=request.POST.get(
                "address_line_2"
            ),

            postal_code=request.POST.get(
                "postal_code"
            ),

        )

        cart.shipping_address = address

        cart.save(

            update_fields=[

                "shipping_address"

            ]

        )

        messages.success(

            request,

            "Customer address added successfully."

        )

        return redirect(

            "cart:staff_cart_detail",

            cart.id,

        )

    context = {

        "cart": cart,

        "is_staff_mode": True,

    }

    return render(

        request,

        "orders/address_add.html",

        context,

    )


@login_required
def edit_customer_address_view(
    request,
    cart_id,
    address_id
):

    cart = get_object_or_404(
        Cart,
        id=cart_id,
        assigned_staff=request.user,
    )

    address = get_object_or_404(
        CustomerAddress,
        id=address_id,
        user=cart.user,
    )

    if request.method == "POST":

        form = CustomerAddressForm(
            request.POST,
            instance=address,
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Address updated successfully."
            )

            return redirect(
                "orders:payment",
                cart.id,
            )

    else:

        form = CustomerAddressForm(
            instance=address,
        )

    context = {

        "cart": cart,

        "address": address,

        "form": form,

        "is_staff_mode": True,

    }

    return render(
        request,
        "orders/address_form.html",
        context,
    )

@login_required
def customer_address_list_view(
    request,
    cart_id
):

    cart = get_object_or_404(

        Cart,

        id=cart_id,

        assigned_staff=request.user,

    )

    addresses = (

        CustomerAddress.objects

        .filter(
            user=cart.user
        )

        .order_by(
            "-is_default"
        )

    )

    next_url = request.GET.get(
        "next",
        request.META.get(
            "HTTP_REFERER",
            ""
        )
    )

    context = {

        "cart": cart,

        "addresses": addresses,

        "is_staff_mode": True,

    }

    return render(

        request,

        "orders/address_list.html",

        context,

    )


@login_required
def select_customer_address_view(
    request,
    cart_id,
    address_id
):

    cart = get_object_or_404(

        Cart,

        id=cart_id,

        assigned_staff=request.user,

    )

    address = get_object_or_404(

        CustomerAddress,

        id=address_id,

        user=cart.user,

    )

    cart.shipping_address = address

    cart.save(

        update_fields=[

            "shipping_address"

        ]

    )

    messages.success(

        request,

        "Address selected."

    )

    next_url = request.GET.get("next")

    if next_url:
        return redirect(next_url)
    return redirect("orders:customer-address-list",cart.id,)


@login_required
def delete_customer_address_view(
    request,
    cart_id,
    address_id
):

    cart = get_object_or_404(

        Cart,

        id=cart_id,

        assigned_staff=request.user,

    )

    address = get_object_or_404(

        CustomerAddress,

        id=address_id,

        user=cart.user,

    )

    if cart.shipping_address_id == address.id:

        cart.shipping_address = None

        cart.save(

            update_fields=[

                "shipping_address"

            ]

        )

    address.delete()

    messages.success(

        request,

        "Address deleted successfully."

    )

    return redirect(

        "orders:customer-address-list",

        cart.id,

    )


from django.http import Http404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import (
    get_object_or_404,
    redirect,
)
from django.utils import timezone

from cart.models import Cart
from wallet.models import Wallet
from notifications.services import (
    create_notification
)


@login_required
@transaction.atomic
def approve_order_view(
    request,
    cart_id
):

    if not request.user.is_superuser:

        raise Http404

    cart = get_object_or_404(

        Cart,

        id=cart_id,

        status="waiting_approval",

    )

    customer_wallet = (

        Wallet.objects

        .select_for_update()

        .get(

            user=cart.user

        )

    )

    staff_wallet = (

        Wallet.objects

        .select_for_update()

        .get(

            user=cart.assigned_staff

        )

    )

    # ==========================================
    # CUSTOMER REWARD
    # ==========================================

    customer_wallet.balance_usd += (

        cart.total_staff_cost

        +

        cart.total_profit

    )

    customer_wallet.total_profit += (

        cart.total_profit

    )

    customer_wallet.save()

    Transaction.objects.create(
        user=cart.user,
        transaction_type="order_profit",
        status="completed",
        crypto_type="USDT",
        display_currency="USD",
        display_amount=(
        cart.total_staff_cost +
        cart.total_profit
        ),
        amount_usd=(
            cart.total_staff_cost +
            cart.total_profit
            ),
        crypto_amount=0,
        exchange_rate=1,
        wallet_address="ORDER",
        note=f"Order #{cart.id} approved",
        )

    # ==========================================
    # STAFF REWARD
    # ==========================================

    staff_wallet.balance_usd += (

        cart.total_staff_cost

        +

        cart.total_profit

    )

    staff_wallet.total_profit += (

        cart.total_profit

    )

    staff_wallet.save()

    # ==========================================
    # UPDATE PRODUCT SALES
    # ==========================================

    for item in cart.items.select_related("store_product", "store_product__warehouse_product",):
        store_product = item.store_product

        warehouse_product = (
        store_product.warehouse_product
            )

        # Store Product Sales

        store_product.sales_count += (
        item.quantity
        )

        store_product.save(
        update_fields=[
            "sales_count"
        ]
        )

        # Warehouse Product Sales

        warehouse_product.order_count += (
            item.quantity
            )

        warehouse_product.save(
            update_fields=[
            "order_count"
        ]
        )

    # ==========================================
    # COMPLETE ORDER
    # ==========================================

    cart.status = "completed"

    cart.completed_at = timezone.now()

    cart.is_active = False

    cart.save(

        update_fields=[

            "status",

            "completed_at",

            "is_active",

        ]

    )

    # ==========================================
    # CUSTOMER NOTIFICATION
    # ==========================================

    create_notification(

        user=cart.user,

        notification_type="order",

        title="Order Approved",

        message=(

            f"Your order has been approved. "

            f"${cart.customer_total} "

            f"has been credited to your wallet."

        ),

        send_email=True,

    )

    # ==========================================
    # STAFF NOTIFICATION
    # ==========================================

    create_notification(

        user=cart.assigned_staff,

        notification_type="wallet",

        title="Order Approved",

        message=(

            f"Order {cart.id} "

            f"has been approved. "

            f"${cart.total_staff_cost + cart.total_profit} "

            f"has been credited to your wallet."

        ),

        send_email=True,

    )

    messages.success(

        request,

        "Order approved successfully."

    )

    return redirect(

        "dashboard:index"

    )


def delet(request):
    return render(request, "orders/ordeS_detail.html")







