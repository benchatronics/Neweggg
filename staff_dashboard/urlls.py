from django.urls import path
from . import views

app_name = "staff_dashboard"

urlpatterns = [

    path(
        "",
        views.dashboard_view,
        name="dashboard"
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
"""
    #path(
        #"orders/",
        #views.order_list_view,
        #name="orders"
    #),

    path(
        "wallets/",
        views.wallet_overview_view,
        name="wallets"
    ),

    path(
        "deposits/",
        views.deposit_list_view,
        name="deposits"
    ),

    path(
        "withdrawals/",
        views.withdrawal_list_view,
        name="withdrawals"
    ),

    path(
        "transactions/",
        views.transaction_list_view,
        name="transactions"
    ),
"""

]