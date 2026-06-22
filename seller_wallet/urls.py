# =========================================================
# SELLER WALLET URLS
# seller_wallet/urls.py
# =========================================================

from django.urls import path

from seller_wallet.views import (

    SellerWalletAPIView,

    SellerTransactionAPIView,

    StoreEarningAPIView,

    PayoutRequestAPIView,

    RequestPayoutAPIView,
)


urlpatterns = [

    # =====================================================
    # WALLET
    # =====================================================

    path(

        '',

        SellerWalletAPIView.as_view(),

        name='seller-wallet',

    ),

    # =====================================================
    # TRANSACTIONS
    # =====================================================

    path(

        'transactions/',

        SellerTransactionAPIView.as_view(),

        name='seller-transactions',

    ),

    # =====================================================
    # EARNINGS
    # =====================================================

    path(

        'earnings/',

        StoreEarningAPIView.as_view(),

        name='store-earnings',

    ),

    # =====================================================
    # PAYOUTS
    # =====================================================

    path(

        'payouts/',

        PayoutRequestAPIView.as_view(),

        name='payout-requests',

    ),

    # =====================================================
    # REQUEST PAYOUT
    # =====================================================

    path(

        'request-payout/',

        RequestPayoutAPIView.as_view(),

        name='request-payout',

    ),

]