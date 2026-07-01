# =========================================================
# wallet/urls.py
# =========================================================

from django.urls import path
from . import views

from wallet.views import (
    create_deposit_view,
    create_withdrawal_view,
    deposit_payment_view,
    wallet_dashboard,
    withdrawal_success_view,
    deposit_verification_view,
    set_withdrawal_pin_view,
)

app_name = 'wallet'

urlpatterns = [

    # Payment Details
    path(
        "payment/<uuid:transaction_id>/",
        views.payment_details_view,
        name="payment_details",
        ),

    path("my-reports", views.reports, name="reports"),

    path("update-currency/", views.update_currency,
    name="update_currency"),

    path(
        '',
        wallet_dashboard,
        name='dashboard'
    ),

    # =====================================================
    # DEPOSIT
    # =====================================================

    path(
        'deposit/',
        create_deposit_view,
        name='deposit'
    ),

    path(
        'deposit/<int:deposit_id>/payment/',
        deposit_payment_view,
        name='deposit_payment'
    ),

    path(
        'deposit/<int:deposit_id>/verification/',
        deposit_verification_view,
        name='deposit_verification'
    ),

    # =====================================================
    # WITHDRAWAL
    # =====================================================

    path(
        'withdrawal/',
        create_withdrawal_view,
        name='withdrawal'
    ),

    path(
        'withdrawal/<int:withdrawal_id>/success/',
        withdrawal_success_view,
        name='withdrawal_success'
    ),

    # =====================================================
    # WITHDRAWAL PIN
    # =====================================================

    path(
        'withdrawal/set-pin/',
        set_withdrawal_pin_view,
        name='set_withdrawal_pin'
    ),

]