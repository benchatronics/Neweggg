from decimal import Decimal
#from staff_dashboard.decorators import staff_required
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Count, Sum
from django.shortcuts import (
    get_object_or_404,
    redirect,
    render,
)
from accounts.models import (
    CustomerProfile,
    CustomerAddress,
)
from django.utils import timezone

from accounts.models import (
    CustomerProfile,
)

from cart.models import (
    Cart,
)

from notifications.models import (
    Notification,
)

from notifications.services import (
    create_notification,
)

from wallet.models import (
    Deposit,
    Transaction,
    Wallet,
    Withdrawal,
)

from .decorators import (
    staff_required,
)

@staff_required
def dashboard_links(request):
    return render(request, "staff_dashboard/dashboard_links.html")

@login_required
@staff_required
def customer_list_view(request):

    customers = (

        CustomerProfile.objects

        .filter(
            assigned_staff=request.user
        )

        .select_related(
            "user",
            "user__wallet",
        )

    )

    for customer in customers:

        customer.order_count = customer.user.carts.count()

        customer.deposit_count = (
            customer.user.deposits.count()
        )

        customer.withdrawal_count = (
            customer.user.withdrawals.count()
        )

    return render(
        request,
        "staff_dashboard/customers.html",
        {
            "customers": customers,
            "active_tab": "staff_dashboard",
        }
    )


@login_required
@staff_required
def customer_detail_view(
    request,
    user_id
):

    customer = get_object_or_404(

        CustomerProfile.objects.select_related(
            "user",
            "user__wallet",
        ),

        user_id=user_id,

        assigned_staff=request.user,

    )

    carts = (

        Cart.objects

        .filter(
            user=customer.user
        )

        .order_by(
            "-created_at"
        )[:10]

    )

    deposits = (

        Deposit.objects

        .filter(
            user=customer.user
        )

        .order_by(
            "confirmed_at"
        )[:10]

    )

    withdrawals = (

        Withdrawal.objects

        .filter(
            user=customer.user
        )

        .order_by(
            "approved_at"
        )[:10]

    )

    transactions = (

        Transaction.objects

        .filter(
            user=customer.user
        )

        .order_by(
            "-created_at"
        )[:15]

    )

    notifications = (

        Notification.objects

        .filter(
            user=customer.user
        )

        .order_by(
            "-created_at"
        )[:10]

    )

    context = {

        "customer": customer,

        "wallet": customer.user.wallet,

        "carts": carts,

        "deposits": deposits,

        "withdrawals": withdrawals,

        "transactions": transactions,

        "notifications": notifications,

        "active_tab": "staff_dashboard",

    }

    return render(

        request,

        "staff_dashboard/customer_detail.html",

        context,

    )


@login_required
@staff_required
def customer_wallet_view(
    request,
    user_id
):

    customer = get_object_or_404(

        CustomerProfile.objects.select_related(
            "user",
            "user__wallet",
        ),

        user_id=user_id,

        assigned_staff=request.user,

    )

    wallet = customer.user.wallet

    deposits = (

        Deposit.objects

        .filter(
            user=customer.user
        )

        .order_by("confirmed_at")[:20]

    )

    withdrawals = (

        Withdrawal.objects

        .filter(
            user=customer.user
        )

        .order_by("approved_at")[:20]

    )

    transactions = (

        Transaction.objects

        .filter(
            user=customer.user
        )

        .order_by("-created_at")[:30]

    )

    context = {

        "customer": customer,

        "wallet": wallet,

        "deposits": deposits,

        "withdrawals": withdrawals,

        "transactions": transactions,

        "active_tab": "staff_dashboard",

    }

    return render(

        request,

        "staff_dashboard/customer_wallet.html",

        context,

    )



@login_required
@staff_required
def customer_orders_view(
    request,
    user_id
):

    customer = get_object_or_404(

        CustomerProfile.objects.select_related(
            "user",
        ),

        user_id=user_id,

        assigned_staff=request.user,

    )

    carts = (

        Cart.objects

        .filter(
            user=customer.user
        )

        .prefetch_related(
            "items",
        )

        .order_by(
            "-created_at"
        )

    )

    total_carts = carts.count()

    active_carts = carts.filter(
        status="active"
    ).count()

    awaiting_payment = carts.filter(
        status="customer_notified"
    ).count()

    completed_carts = carts.filter(
        status="completed"
    ).count()

    total_customer_spent = sum(
        cart.customer_total
        for cart in carts
    )

    context = {

        "customer": customer,

        "carts": carts,

        "total_carts": total_carts,

        "active_carts": active_carts,

        "awaiting_payment": awaiting_payment,

        "completed_carts": completed_carts,

        "total_customer_spent": total_customer_spent,

        "active_tab": "staff_dashboard",

    }

    return render(

        request,

        "staff_dashboard/customer_orders.html",

        context,

    )


@login_required
@staff_required
def customer_transactions_view(
    request,
    user_id
):

    customer = get_object_or_404(

        CustomerProfile.objects.select_related(
            "user",
        ),

        user_id=user_id,

        assigned_staff=request.user,

    )

    transactions = (

        Transaction.objects

        .filter(
            user=customer.user
        )

        .order_by(
            "-created_at"
        )

    )

    context = {

        "customer": customer,

        "transactions": transactions,

        "active_tab": "staff_dashboard",

    }

    return render(

        request,

        "staff_dashboard/customer_transactions.html",

        context,

    )


@login_required
@staff_required
def customer_deposits_view(
    request,
    user_id
):

    customer = get_object_or_404(

        CustomerProfile.objects.select_related(
            "user"
        ),

        user_id=user_id,

        assigned_staff=request.user,

    )

    deposits = (

        Deposit.objects

        .filter(
            user=customer.user
        )

        .select_related(
            "transaction"
        )

        .order_by(
            "confirmed_at"
        )

    )

    return render(

        request,

        "staff_dashboard/customer_deposits.html",

        {

            "customer": customer,

            "deposits": deposits,

            "active_tab": "staff_dashboard",

        }

    )


@login_required
@staff_required
def customer_withdrawals_view(
    request,
    user_id
):

    customer = get_object_or_404(

        CustomerProfile.objects.select_related(
            "user"
        ),

        user_id=user_id,

        assigned_staff=request.user,

    )

    withdrawals = (

        Withdrawal.objects

        .filter(
            user=customer.user
        )

        .select_related(
            "transaction"
        )

        .order_by(
            "approved_at"
        )

    )

    return render(

        request,

        "staff_dashboard/customer_withdrawals.html",

        {

            "customer": customer,

            "withdrawals": withdrawals,

            "active_tab": "staff_dashboard",

        }

    )



@login_required
@staff_required
def customer_addresses_view(
    request,
    user_id
):

    customer = get_object_or_404(

        CustomerProfile.objects.select_related(
            "user"
        ),

        user_id=user_id,

        assigned_staff=request.user,

    )

    addresses = (

        CustomerAddress.objects

        .filter(
            user=customer.user
        )

        .order_by(
            "-is_default"
        )

    )

    latest_cart = (

        Cart.objects

        .filter(
            user=customer.user
        )

        .order_by(
            "-created_at"
        )

        .first()

    )

    return render(

        request,

        "staff_dashboard/customer_addresses.html",

        {

            "customer": customer,

            "addresses": addresses,

            "cart": latest_cart,

            "active_tab": "staff_dashboard",

        }

    )

@login_required
@staff_required
def customer_notifications_view(
    request,
    user_id
):

    customer = get_object_or_404(

        CustomerProfile.objects.select_related(
            "user"
        ),

        user_id=user_id,

        assigned_staff=request.user,

    )

    notifications = (

        Notification.objects

        .filter(
            user=customer.user
        )

        .order_by(
            "-created_at"
        )

    )

    return render(

        request,

        "staff_dashboard/customer_notifications.html",

        {

            "customer": customer,

            "notifications": notifications,

            "active_tab": "staff_dashboard",

        }

    )

@login_required
@staff_required
def dashboard_view(request):

    customers = (
        CustomerProfile.objects
        .filter(
            assigned_staff=request.user
        )
        .select_related("user")
    )

    orders = (
        Cart.objects
        .filter(
            assigned_staff=request.user
        )
        .select_related(
            "user",
            "store",
        )
    )

    recent_customers = (
        customers
        .order_by("-created_at")[:10]
    )

    recent_orders = (
        orders
        .order_by("-created_at")[:10]
    )

    wallet_volume = (
        orders.aggregate(
            total=Sum("customer_total")
        )["total"]
        or Decimal("0.00")
    )

    context = {

        # Customers
        "total_customers":
        customers.count(),

        "active_customer_count":
        customers.filter(
            account_status="active"
        ).count(),

        # Orders
        "pending_orders":
        orders.exclude(
            status="completed"
        ).count(),

        "waiting_approval":
        orders.filter(
            status="waiting_approval"
        ).count(),

        "completed_orders":
        orders.filter(
            status="completed"
        ).count(),

        # Financial
        "wallet_volume":
        wallet_volume,

        # Deposits / Withdrawals
        "deposit_count":
        Deposit.objects.filter(
            user__customer_profile__assigned_staff=request.user
        ).count(),

        "withdrawal_count":
        Withdrawal.objects.filter(
            user__customer_profile__assigned_staff=request.user
        ).count(),

        # Recent Activity
        "recent_customers":
        recent_customers,

        "recent_orders":
        recent_orders,

        "active_tab":
        "staff_dashboard",
    }

    return render(
        request,
        "staff_dashboard/dashboard.html",
        context,
    )


@login_required
@staff_required
def pending_deposits_view(
    request
):

    deposits = (
        Deposit.objects
        .filter(
        user__customer_profile__assigned_staff=request.user,
        is_confirmed=False,
        ).exclude(
        transaction__status="rejected"
    )
    .select_related(
        "user",
        "transaction",
    )
    .order_by(
        "-transaction__created_at"
    )
    )


    context = {

        "deposits": deposits,

        "active_tab": "staff_dashboard",

    }

    return render(

        request,

        "staff_dashboard/pending_deposits.html",

        context,

    )


@login_required
@staff_required
def approve_deposit_view(
    request,
    deposit_id
):

    deposit = get_object_or_404(

        Deposit,

        id=deposit_id,

        user__customer_profile__assigned_staff=
        request.user,

        is_confirmed=False,

    )

    deposit.confirmed_by = request.user

    deposit.confirm_deposit()

    create_notification(

        user=deposit.user,

        notification_type="wallet",

        title="Deposit Approved",

        message=(

            f"Your deposit of "
            f"${deposit.transaction.amount_usd} "
            f"has been approved."

        ),

        send_email=True,

    )

    messages.success(

        request,

        "Deposit approved successfully."

    )

    return redirect(

        "staff_dashboard:pending_deposits"

    )



@login_required
@staff_required
def deposit_detail_view(
    request,
    deposit_id
):

    deposit = get_object_or_404(

        Deposit.objects.select_related(
            "user",
            "transaction",
            "deposit_wallet",
        ),

        id=deposit_id,

        user__customer_profile__assigned_staff=request.user,

    )

    return render(

        request,

        "staff_dashboard/deposit_detail.html",

        {
            "deposit": deposit,
            "active_tab": "staff_dashboard",
        }

    )


@login_required
@staff_required
def reject_deposit_view(
    request,
    deposit_id
):

    deposit = get_object_or_404(

        Deposit,

        id=deposit_id,

        user__customer_profile__assigned_staff=
        request.user,

        is_confirmed=False,

    )

    deposit.transaction.status = "rejected"

    deposit.transaction.admin_note = (
        "Deposit rejected by staff."
    )

    deposit.transaction.save(

        update_fields=[

            "status",

            "admin_note",

        ]

    )

    create_notification(

        user=deposit.user,

        notification_type="wallet",

        title="Deposit Rejected",

        message=(

            f"Your deposit of "

            f"${deposit.transaction.amount_usd} "

            f"was rejected."

        ),

        send_email=True,

    )

    messages.success(

        request,

        "Deposit rejected."

    )

    return redirect(

        "staff_dashboard:pending_deposits"

    )




@login_required
def pending_withdrawals_view(request):

    withdrawals = (

        Withdrawal.objects

        .filter(
            user__customer_profile__assigned_staff=request.user,
            approved=False,
            rejected=False,
            sent=False,
        )

        .select_related(
            "user",
            "transaction",
        )

        .order_by(
            "-transaction__created_at"
        )

    )

    return render(
        request,
        "staff_dashboard/pending_withdrawals.html",
        {
            "withdrawals": withdrawals,
            "active_tab": "staff_dashboard",
        }
    )


@login_required
@staff_required
def withdrawal_detail_view(
    request,
    withdrawal_id
):

    withdrawal = get_object_or_404(

        Withdrawal.objects.select_related(
            "user",
            "transaction",
            "user__wallet",
        ),

        id=withdrawal_id,

        user__customer_profile__assigned_staff=request.user,

    )

    return render(
        request,
        "staff_dashboard/withdrawal_detail.html",
        {
            "withdrawal": withdrawal,
            "transaction": withdrawal.transaction,
            "wallet": withdrawal.user.wallet,
            "active_tab": "staff_dashboard",
        }
    )

@login_required
@staff_required
def approve_withdrawal_view(
    request,
    withdrawal_id
):

    withdrawal = get_object_or_404(

        Withdrawal,

        id=withdrawal_id,

        user__customer_profile__assigned_staff=request.user,

        approved=False,

        rejected=False,

    )

    withdrawal.approve_withdrawal(
        admin_user=request.user
    )

    messages.success(
        request,
        "Withdrawal approved."
    )

    return redirect(
        "staff_dashboard:withdrawal_detail",
        withdrawal.id
    )




@login_required
@staff_required
def reject_withdrawal_view(
    request,
    withdrawal_id
):

    withdrawal = get_object_or_404(

        Withdrawal,

        id=withdrawal_id,

        user__customer_profile__assigned_staff=request.user,

        approved=False,

        rejected=False,

    )

    reason = request.POST.get(
        "reason",
        "Rejected by staff"
    )

    withdrawal.reject_withdrawal(

        reason=reason,

        admin_user=request.user,

    )

    messages.success(
        request,
        "Withdrawal rejected."
    )

    return redirect(
        "staff_dashboard:pending_withdrawals"
    )


@login_required
@staff_required
def complete_withdrawal_view(
    request,
    withdrawal_id
):

    withdrawal = get_object_or_404(

        Withdrawal,

        id=withdrawal_id,

        user__customer_profile__assigned_staff=request.user,

        approved=True,

        sent=False,

    )

    tx_hash = request.POST.get(
        "tx_hash"
    )

    withdrawal.complete_withdrawal(
        tx_hash=tx_hash
    )

    messages.success(
        request,
        "Withdrawal marked as sent."
    )

    return redirect(
        "staff_dashboard:withdrawal_detail",
        withdrawal.id
    )


@login_required
@staff_required
def pending_orders_view(request):

    orders = (

        Cart.objects

        .filter(
            user__customer_profile__assigned_staff=request.user,
        )

        .exclude(
            status="completed"
        )

        .select_related(
            "user",
            "store",
        )

        .order_by(
            "-created_at"
        )

    )

    return render(

        request,

        "staff_dashboard/pending_orders.html",

        {

            "orders": orders,

            "active_tab": "staff_dashboard",

        }

    )



@login_required
@staff_required
def order_detail_view(
    request,
    cart_id
):

    order = get_object_or_404(

        Cart.objects.select_related(
            "user",
            "store",
        ).prefetch_related(
            "items",
            "items__store_product",
        ),

        id=cart_id,

        user__customer_profile__assigned_staff=request.user,

    )

    return render(

        request,

        "staff_dashboard/order_detail.html",

        {

            "order": order,

            "items": order.items.all(),

            "active_tab": "staff_dashboard",

        }

    )



@login_required
@staff_required
def approve_order_view(
    request,
    cart_id
):

    order = get_object_or_404(

        Cart,

        id=cart_id,

        user__customer_profile__assigned_staff=request.user,

    )

    order.status = "customer_paid"

    order.save(
        update_fields=[
            "status",
        ]
    )

    messages.success(
        request,
        "Order approved."
    )

    return redirect(
        "staff_dashboard:order_detail",
        order.id
    )



@login_required
@staff_required
@transaction.atomic
def complete_order_view(
    request,
    cart_id
):

    order = get_object_or_404(

        Cart.objects.select_related(
            "user",
            "assigned_staff",
        ),

        id=cart_id,

        user__customer_profile__assigned_staff=request.user,

        status="customer_paid",

    )

    customer_wallet = (

        Wallet.objects

        .select_for_update()

        .get(
            user=order.user
        )

    )

    staff_wallet = (

        Wallet.objects

        .select_for_update()

        .get(
            user=order.assigned_staff
        )

    )

    # ==========================================
    # CUSTOMER CREDIT
    # ==========================================

    customer_reward = (

        order.total_staff_cost

        +

        order.total_profit

    )

    customer_wallet.balance_usd += (

        customer_reward

    )

    customer_wallet.total_profit += (

        order.total_profit

    )

    customer_wallet.save()

    Transaction.objects.create(

        user=order.user,

        transaction_type="order_profit",

        status="completed",

        crypto_type="USDT",

        display_currency="USD",

        display_amount=customer_reward,

        amount_usd=customer_reward,

        crypto_amount=0,

        exchange_rate=1,

        wallet_address="ORDER",

        note=(
            f"Order {order.id} completed"
        ),

    )

    # ==========================================
    # STAFF CREDIT
    # ==========================================

    staff_reward = (

        order.total_staff_cost

        +

        order.total_profit

    )

    staff_wallet.balance_usd += (

        staff_reward

    )

    staff_wallet.total_profit += (

        order.total_profit

    )

    staff_wallet.save()

    Transaction.objects.create(

        user=order.assigned_staff,

        transaction_type="order_credit",

        status="completed",

        crypto_type="USDT",

        display_currency="USD",

        display_amount=staff_reward,

        amount_usd=staff_reward,

        crypto_amount=0,

        exchange_rate=1,

        wallet_address="ORDER",

        note=(
            f"Order {order.id} completed"
        ),

    )

    # ==========================================
    # UPDATE PRODUCT SALES
    # ==========================================

    for item in order.items.select_related(
    "store_product",
    "store_product__warehouse_product",):
        store_product = item.store_product

        warehouse_product = (
        store_product.warehouse_product
        )

        store_product.sales_count += (
            item.quantity
        )

        store_product.save(
            update_fields=[
                "sales_count"
            ]
        )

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

    order.status = "completed"

    order.completed_at = timezone.now()

    order.is_active = False

    order.save(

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

        user=order.user,

        notification_type="order",

        title="Order Completed",

        message=(

            f"Order #{order.id} "

            f"has been completed successfully. "

            f"${customer_reward} has been credited "

            f"to your wallet."

        ),

        send_email=True,

    )

    # ==========================================
    # STAFF NOTIFICATION
    # ==========================================

    create_notification(

        user=order.assigned_staff,

        notification_type="order",

        title="Order Completed",

        message=(

            f"Order #{order.id} "

            f"has been completed successfully. "

            f"${staff_reward} has been credited "

            f"to your wallet."

        ),

        send_email=True,

    )

    messages.success(

        request,

        "Order completed successfully."

    )

    return redirect(

        "staff_dashboard:order_detail",

        order.id,

    )


