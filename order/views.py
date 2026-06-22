# =========================================================
# order/views.py
# =========================================================

from django.db.models import Prefetch
from django.http import HttpResponse

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import (
    IsAuthenticated,
)
from rest_framework import status

from order.models import (
    Order,
    OrderItem,
)

from order.serializers import (

    CreateOrderSerializer,

    VerifyOrderPINSerializer,

    PayOrderSerializer,

    OrderListSerializer,

    OrderDetailsSerializer,
)

from order.services.order_service import (

    create_order,

    verify_order_pin,

    pay_order,
)

from order.services.pdf_service import (

    generate_order_invoice_pdf,

    generate_order_receipt_pdf,
)

from newegg_app.models import Store


# =========================================================
# ORDER QUERYSET
# =========================================================

def get_user_orders_queryset(
    *,
    user,
):

    # =====================================================
    # ADMIN
    # =====================================================

    if user.is_superuser:

        return Order.objects.all()

    # =====================================================
    # STAFF
    # =====================================================

    if user.is_staff:

        return Order.objects.filter(
            assigned_staff=user
        )

    # =====================================================
    # CUSTOMER
    # =====================================================

    return Order.objects.filter(
        user=user
    )


# =========================================================
# DOWNLOAD INVOICE
# =========================================================

class DownloadInvoiceAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
        order_id
    ):

        try:

            order = (

                get_user_orders_queryset(
                    user=request.user
                )

                .prefetch_related(
                    'items'
                )

                .get(
                    id=order_id
                )

            )

        except Order.DoesNotExist:

            return Response(

                {

                    'success': False,

                    'message': (
                        'Order not found.'
                    ),

                },

                status=status.HTTP_404_NOT_FOUND

            )

        pdf = generate_order_invoice_pdf(
            order=order
        )

        response = HttpResponse(

            pdf,

            content_type='application/pdf'

        )

        response[
            'Content-Disposition'
        ] = (

            f'attachment; '

            f'filename="invoice-'

            f'{order.order_number}.pdf"'

        )

        return response


# =========================================================
# DOWNLOAD RECEIPT
# =========================================================

class DownloadReceiptAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
        order_id
    ):

        try:

            order = (

                get_user_orders_queryset(
                    user=request.user
                )

                .select_related(
                    'receipt'
                )

                .get(
                    id=order_id
                )

            )

        except Order.DoesNotExist:

            return Response(

                {

                    'success': False,

                    'message': (
                        'Order not found.'
                    ),

                },

                status=status.HTTP_404_NOT_FOUND

            )

        pdf = generate_order_receipt_pdf(
            order=order
        )

        response = HttpResponse(

            pdf,

            content_type='application/pdf'

        )

        response[
            'Content-Disposition'
        ] = (

            f'attachment; '

            f'filename="receipt-'

            f'{order.order_number}.pdf"'

        )

        return response


# =========================================================
# CREATE ORDER
# =========================================================

class CreateOrderAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def post(
        self,
        request
    ):

        # =================================================
        # ONLY STAFF / ADMIN
        # =================================================

        if not (

            request.user.is_staff

            or

            request.user.is_superuser

        ):

            return Response(

                {

                    'success': False,

                    'message': (
                        'Only staff/admin '
                        'can create orders.'
                    ),

                },

                status=status.HTTP_403_FORBIDDEN

            )

        serializer = CreateOrderSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        data = serializer.validated_data

        # =================================================
        # STORE
        # =================================================

        store = Store.objects.get(
            id=data['store_id']
        )

        # =================================================
        # CUSTOMER
        # =================================================

        customer = data['user']

        customer_profile = getattr(
            customer,
            'customer_profile',
            None
        )

        assigned_staff = getattr(
            customer_profile,
            'assigned_staff',
            None
        )

        # =================================================
        # STAFF VALIDATION
        # =================================================

        if (

            request.user.is_staff

            and

            not request.user.is_superuser

        ):

            if assigned_staff != request.user:

                return Response(

                    {

                        'success': False,

                        'message': (
                            'You cannot create '
                            'orders for this user.'
                        ),

                    },

                    status=status.HTTP_403_FORBIDDEN

                )

        try:

            order = create_order(

                # =========================================
                # CUSTOMER
                # =========================================

                user=customer,

                # =========================================
                # STORE
                # =========================================

                store=store,

                items=data['items'],

                # =========================================
                # STAFF FLOW
                # =========================================

                created_by=request.user,

                assigned_staff=(

                    request.user

                    if request.user.is_staff

                    else None

                ),

                order_source=(

                    'admin'

                    if request.user.is_superuser

                    else 'staff'

                ),

                # =========================================
                # PAYMENT
                # =========================================

                payment_method=(
                    data['payment_method']
                ),

                # =========================================
                # SHIPPING
                # =========================================

                shipping_address=(
                    data['shipping_address']
                ),

                shipping_city=(
                    data.get(
                        'shipping_city'
                    )
                ),

                shipping_state=(
                    data.get(
                        'shipping_state'
                    )
                ),

                shipping_country=(
                    data.get(
                        'shipping_country'
                    )
                ),

                shipping_postal_code=(
                    data.get(
                        'shipping_postal_code'
                    )
                ),

            )

            return Response(

                {

                    'success': True,

                    'message': (
                        'Order created successfully.'
                    ),

                    'data': {

                        'order_id': order.id,

                        'order_number': (
                            order.order_number
                        ),

                        'status': order.status,

                        'payment_status': (
                            order.payment_status
                        ),

                        'total_charge': (
                            order.total_charge
                        ),

                        'assigned_staff': (

                            order.assigned_staff.id

                            if order.assigned_staff
                            else None

                        ),

                    }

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


# =========================================================
# VERIFY ORDER PIN
# =========================================================

class VerifyOrderPINAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def post(
        self,
        request
    ):

        serializer = VerifyOrderPINSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        data = serializer.validated_data

        try:

            order = (

                get_user_orders_queryset(
                    user=request.user
                )

                .get(
                    id=data['order_id']
                )

            )

        except Order.DoesNotExist:

            return Response(

                {

                    'success': False,

                    'message': (
                        'Order not found.'
                    ),

                },

                status=status.HTTP_404_NOT_FOUND

            )

        # =================================================
        # ONLY CUSTOMER
        # =================================================

        if order.user != request.user:

            return Response(

                {

                    'success': False,

                    'message': (
                        'Only customer can '
                        'verify payment PIN.'
                    ),

                },

                status=status.HTTP_403_FORBIDDEN

            )

        try:

            verify_order_pin(

                order=order,

                raw_pin=data['pin']

            )

            return Response(

                {

                    'success': True,

                    'message': (
                        'PIN verified successfully.'
                    ),

                    'data': {

                        'order_id': order.id,

                        'status': 'pin_verified',

                    }

                }

            )

        except Exception as e:

            return Response(

                {

                    'success': False,

                    'message': str(e),

                },

                status=status.HTTP_400_BAD_REQUEST

            )


# =========================================================
# PAY ORDER
# =========================================================

class PayOrderAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def post(
        self,
        request
    ):

        serializer = PayOrderSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        data = serializer.validated_data

        try:

            order = (

                Order.objects

                .select_related(

                    'payment',

                    'user',

                )

                .prefetch_related(
                    'items'
                )

                .get(

                    id=data['order_id'],

                    user=request.user,

                )

            )

        except Order.DoesNotExist:

            return Response(

                {

                    'success': False,

                    'message': (
                        'Order not found.'
                    ),

                },

                status=status.HTTP_404_NOT_FOUND

            )

        # =================================================
        # ONLY CUSTOMER
        # =================================================

        if order.user != request.user:

            return Response(

                {

                    'success': False,

                    'message': (
                        'Only customer can '
                        'pay for this order.'
                    ),

                },

                status=status.HTTP_403_FORBIDDEN

            )

        try:

            order = pay_order(
                order=order
            )

            return Response(

                {

                    'success': True,

                    'message': (
                        'Order paid successfully.'
                    ),

                    'data': {

                        'order_id': order.id,

                        'order_number': (
                            order.order_number
                        ),

                        'status': order.status,

                        'payment_status': (
                            order.payment_status
                        ),

                        'is_paid': (
                            order.is_paid
                        ),

                        'purchased_at': (
                            order.purchased_at
                        ),

                    }

                }

            )

        except Exception as e:

            return Response(

                {

                    'success': False,

                    'message': str(e),

                },

                status=status.HTTP_400_BAD_REQUEST

            )


# =========================================================
# ORDER LIST
# =========================================================

class OrderListAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request
    ):

        status_filter = request.GET.get(
            'status'
        )

        queryset = (
            get_user_orders_queryset(
                user=request.user
            )
        )

        # =================================================
        # FILTER STATUS
        # =================================================

        if status_filter:

            queryset = queryset.filter(
                status=status_filter
            )

        queryset = queryset.prefetch_related(

            Prefetch(

                'items',

                queryset=OrderItem.objects.only(
                    'id'
                )

            )

        )

        serializer = OrderListSerializer(

            queryset,

            many=True

        )

        return Response(

            {

                'success': True,

                'count': queryset.count(),

                'results': serializer.data,

            }

        )


# =========================================================
# ORDER DETAILS
# =========================================================

class OrderDetailsAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request,
        order_id
    ):

        try:

            order = (

                get_user_orders_queryset(
                    user=request.user
                )

                .select_related(

                    'payment',

                    'receipt',

                    'store',

                    'assigned_staff',

                    'created_by',

                )

                .prefetch_related(

                    'items',

                    'timeline',

                )

                .get(
                    id=order_id
                )

            )

        except Order.DoesNotExist:

            return Response(

                {

                    'success': False,

                    'message': (
                        'Order not found.'
                    ),

                },

                status=status.HTTP_404_NOT_FOUND

            )

        serializer = OrderDetailsSerializer(
            order
        )

        return Response(

            {

                'success': True,

                'data': serializer.data,

            }

        )