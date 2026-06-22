# =========================================================
# SELLER WALLET ADMIN
# seller_wallet/admin.py
# =========================================================

from django.contrib import admin

from seller_wallet.models import (

    SellerWallet,

    StoreEarning,

    SellerTransaction,

    PayoutRequest,
)


# =========================================================
# SELLER WALLET ADMIN
# =========================================================

@admin.register(SellerWallet)
class SellerWalletAdmin(
    admin.ModelAdmin
):

    list_display = [

        'user',

        'available_balance',

        'pending_balance',

        'withdrawn_balance',

        'total_earnings',

        'total_orders',

    ]

    search_fields = [

        'user__username',

        'user__email',

    ]


# =========================================================
# STORE EARNING ADMIN
# =========================================================

@admin.register(StoreEarning)
class StoreEarningAdmin(
    admin.ModelAdmin
):

    list_display = [

        'user',

        'store',

        'order',

        'amount',

        'status',

        'created_at',

    ]

    list_filter = [

        'status',

    ]


# =========================================================
# SELLER TRANSACTION ADMIN
# =========================================================

@admin.register(SellerTransaction)
class SellerTransactionAdmin(
    admin.ModelAdmin
):

    list_display = [

        'wallet',

        'transaction_type',

        'status',

        'amount',

        'created_at',

    ]

    list_filter = [

        'transaction_type',

        'status',

    ]


# =========================================================
# PAYOUT REQUEST ADMIN
# =========================================================

@admin.register(PayoutRequest)
class PayoutRequestAdmin(
    admin.ModelAdmin
):

    list_display = [

        'wallet',

        'amount',

        'crypto_type',

        'status',

        'created_at',

    ]

    list_filter = [

        'status',

        'crypto_type',

    ]