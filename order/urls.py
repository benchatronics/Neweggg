# =========================================================
# order/urls.py
# =========================================================

from django.urls import path

from cart.views import (
    CheckoutCartAPIView,
)

from order.views import (

    CreateOrderAPIView,

    VerifyOrderPINAPIView,

    PayOrderAPIView,

    OrderListAPIView,

    OrderDetailsAPIView,

    DownloadInvoiceAPIView,

    DownloadReceiptAPIView,
)

urlpatterns = [

    # =====================================================
    # CHECKOUT CART
    # =====================================================

    path(

        'checkout/',

        CheckoutCartAPIView.as_view(),

        name='checkout-cart',

    ),

    # =====================================================
    # CREATE ORDER
    # =====================================================

    path(

        'create/',

        CreateOrderAPIView.as_view(),

        name='create-order',

    ),

    # =====================================================
    # VERIFY ORDER PIN
    # =====================================================

    path(

        'verify-pin/',

        VerifyOrderPINAPIView.as_view(),

        name='verify-order-pin',

    ),

    # =====================================================
    # PAY ORDER
    # =====================================================

    path(

        'pay/',

        PayOrderAPIView.as_view(),

        name='pay-order',

    ),

    # =====================================================
    # ORDER LIST
    # =====================================================

    path(

        '',

        OrderListAPIView.as_view(),

        name='order-list',

    ),

    # =====================================================
    # ORDER DETAILS
    # =====================================================

    path(

        '<uuid:order_id>/',

        OrderDetailsAPIView.as_view(),

        name='order-details',

    ),

    # =====================================================
    # DOWNLOAD INVOICE
    # =====================================================

    path(

        '<uuid:order_id>/invoice/',

        DownloadInvoiceAPIView.as_view(),

        name='download-invoice',

    ),

    # =====================================================
    # DOWNLOAD RECEIPT
    # =====================================================

    path(

        '<uuid:order_id>/receipt/',

        DownloadReceiptAPIView.as_view(),

        name='download-receipt',

    ),

]