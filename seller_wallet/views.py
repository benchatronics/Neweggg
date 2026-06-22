# =========================================================
# SELLER WALLET VIEWS
# seller_wallet/views.py
# =========================================================

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import (
    IsAuthenticated
)
from rest_framework import status

from seller_wallet.models import (

    SellerWallet,

    StoreEarning,

    SellerTransaction,

    PayoutRequest,
)

from seller_wallet.serializers import (

    RequestPayoutSerializer,

    SellerWalletSerializer,

    StoreEarningSerializer,

    SellerTransactionSerializer,

    PayoutRequestSerializer,
)

from seller_wallet.services import (

    get_or_create_seller_wallet,

    create_payout_request,
)


# =========================================================
# SELLER WALLET
# =========================================================

class SellerWalletAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request
    ):

        wallet = (
            get_or_create_seller_wallet(
                user=request.user
            )
        )

        serializer = (
            SellerWalletSerializer(
                wallet
            )
        )

        return Response(

            {

                'success': True,

                'data': serializer.data,

            }

        )


# =========================================================
# SELLER TRANSACTIONS
# =========================================================

class SellerTransactionAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request
    ):

        wallet = (
            get_or_create_seller_wallet(
                user=request.user
            )
        )

        queryset = (
            SellerTransaction.objects.filter(
                wallet=wallet
            )
        )

        serializer = (
            SellerTransactionSerializer(

                queryset,

                many=True

            )
        )

        return Response(

            {

                'success': True,

                'results': serializer.data,

            }

        )


# =========================================================
# STORE EARNINGS
# =========================================================

class StoreEarningAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request
    ):

        queryset = (
            StoreEarning.objects.select_related(

                'order',

                'store',

            ).filter(
                user=request.user
            )
        )

        serializer = (
            StoreEarningSerializer(

                queryset,

                many=True

            )
        )

        return Response(

            {

                'success': True,

                'results': serializer.data,

            }

        )


# =========================================================
# PAYOUT REQUESTS
# =========================================================

class PayoutRequestAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request
    ):

        wallet = (
            get_or_create_seller_wallet(
                user=request.user
            )
        )

        queryset = (
            PayoutRequest.objects.filter(
                wallet=wallet
            )
        )

        serializer = (
            PayoutRequestSerializer(

                queryset,

                many=True

            )
        )

        return Response(

            {

                'success': True,

                'results': serializer.data,

            }

        )


# =========================================================
# REQUEST PAYOUT
# =========================================================

class RequestPayoutAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def post(
        self,
        request
    ):

        serializer = (
            RequestPayoutSerializer(
                data=request.data
            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        data = serializer.validated_data

        try:

            payout = create_payout_request(

                user=request.user,

                amount=data['amount'],

                wallet_address=(
                    data['wallet_address']
                ),

                crypto_type=(
                    data['crypto_type']
                ),

            )

            response_serializer = (
                PayoutRequestSerializer(
                    payout
                )
            )

            return Response(

                {

                    'success': True,

                    'message': (
                        'Payout request submitted.'
                    ),

                    'data': (
                        response_serializer.data
                    ),

                },

                status=status.HTTP_201_CREATED

            )

        except Exception as e:

            return Response(

                {

                    'success': False,

                    'message': str(e),

                },

                status=status.HTTP_400_BAD_REQUEST

            )