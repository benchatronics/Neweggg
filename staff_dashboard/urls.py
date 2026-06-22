from django.urls import path
from . import views

app_name = "staff_dashboard"

urlpatterns = [
    path("links",views.dashboard_links,
    name="dash_links" ),

    path(
    "",
    views.dashboard_view,
    name="dashboard",
),
    path(
        "customers/",
        views.customer_list_view,
        name="customers"
    ),

    path(
        "customers/<int:user_id>/",
        views.customer_detail_view,
        name="customer_detail"
    ),

    path(
    "staff/customers/<int:user_id>/wallet/",
    views.customer_wallet_view,
    name="customer_wallet",

),

    path(
    "customers/<int:user_id>/orders/",
    views.customer_orders_view,
    name="customer_orders",
),
    path(
    "customers/<int:user_id>/transactions/",
    views.customer_transactions_view,
    name="customer_transactions",
),

    path(
    "customers/<int:user_id>/deposits/",
    views.customer_deposits_view,
    name="customer_deposits",
),

    path(
    "customers/<int:user_id>/withdrawals/",
    views.customer_withdrawals_view,
    name="customer_withdrawals",
),


    path(
    "customers/<int:user_id>/addresses/",
    views.customer_addresses_view,
    name="customer_addresses",
),

    path(
    "customers/<int:user_id>/notifications/",
    views.customer_notifications_view,
    name="customer_notifications",
),
    path(
    "deposits/",
    views.pending_deposits_view,
    name="pending_deposits",
),


    path(
    "deposits/<int:deposit_id>/approve/",
    views.approve_deposit_view,
    name="approve_deposit",
),

    path(
    "deposits/<int:deposit_id>/reject/",
    views.reject_deposit_view,
    name="reject_deposit",
),

    path(
    "deposits/<int:deposit_id>/",
    views.deposit_detail_view,
    name="deposit_detail",
),

    path(
    "withdrawals/",
    views.pending_withdrawals_view,
    name="pending_withdrawals",
),

    path(
    "withdrawals/<int:withdrawal_id>/",
    views.withdrawal_detail_view,
    name="withdrawal_detail",
),

    path(
    "withdrawals/<int:withdrawal_id>/approve/",
    views.approve_withdrawal_view,
    name="approve_withdrawal",
),

    path(
    "withdrawals/<int:withdrawal_id>/reject/",
    views.reject_withdrawal_view,
    name="reject_withdrawal",
),

    path(
    "withdrawals/<int:withdrawal_id>/complete/",
    views.complete_withdrawal_view,
    name="complete_withdrawal",
),



    path(
    "orders/",
    views.pending_orders_view,
    name="pending_orders",
),

    path(
    "orders/<uuid:cart_id>/",
    views.order_detail_view,
    name="order_detail",
),

    path(
    "orders/<uuid:cart_id>/approve/",
    views.approve_order_view,
    name="approve_order",
),

    path(
    "orders/<uuid:cart_id>/complete/",
    views.complete_order_view,
    name="complete_order",
),

]