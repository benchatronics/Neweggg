# =========================================================
# SELLER WALLET SERIALIZERS
# seller_wallet/serializers.py
# =========================================================

from rest_framework import serializers

from seller_wallet.models import (

    SellerWallet,

    StoreEarning,

    SellerTransaction,

    PayoutRequest,
)


# =========================================================
# REQUEST PAYOUT
# =========================================================

class RequestPayoutSerializer(
    serializers.Serializer
):

    amount = serializers.DecimalField(

        max_digits=20,

        decimal_places=2,

    )

    wallet_address = serializers.CharField()

    crypto_type = serializers.CharField(
        default='USDT'
    )


# =========================================================
# SELLER WALLET SERIALIZER
# =========================================================

class SellerWalletSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = SellerWallet

        fields = [

            'id',

            'available_balance',

            'pending_balance',

            'withdrawn_balance',

            'total_earnings',

            'total_orders',

            'is_active',

            'created_at',

        ]


# =========================================================
# STORE EARNING SERIALIZER
# =========================================================

class StoreEarningSerializer(
    serializers.ModelSerializer
):

    order_number = serializers.CharField(
        source='order.order_number',
        read_only=True
    )

    store_name = serializers.CharField(
        source='store.name',
        read_only=True
    )

    class Meta:

        model = StoreEarning

        fields = [

            'id',

            'order_number',

            'store_name',

            'amount',

            'status',

            'description',

            'available_at',

            'created_at',

        ]


# =========================================================
# SELLER TRANSACTION SERIALIZER
# =========================================================

class SellerTransactionSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = SellerTransaction

        fields = [

            'id',

            'transaction_type',

            'status',

            'amount',

            'reference',

            'description',

            'created_at',

        ]


# =========================================================
# PAYOUT REQUEST SERIALIZER
# =========================================================

class PayoutRequestSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = PayoutRequest

        fields = [

            'id',

            'amount',

            'wallet_address',

            'crypto_type',

            'status',

            'approved_at',

            'paid_at',

            'admin_note',

            'created_at',

        ]