from django.urls import path

from . import views
from . import wallet_view as wallet
from . import warehouse_store_view as view
from . import staff_views as staff
from . import staff_cart_view as product_detail

app_name = "newegg_app"

urlpatterns = [

    # =====================================================
    # MAIN DASHBOARD
    # =====================================================

    path(
        "dashboard/",
        views.dashboard_view,
        name="dashboard",
    ),
    path(
    "warehouse/product/<int:product_id>/",
    view.warehouse_product_detail,
    name="warehouse_product_detail",
),


    path(
    "warehouse/unimport/<int:product_id>/",
    view.unimport_product_view,
    name="unimport_product",
),

    # =====================================================
    # MARKETPLACE
    # =====================================================

    path("marketplace/", staff.marketplace_view, name="marketplace",),

    # =====================================================
    # WAREHOUSE
    # =====================================================

    path(
        "warehouse/",
        view.warehouse_view,
        name="warehouse",
    ),

    # =====================================================
    # MY IMPORTED PRODUCTS
    # =====================================================

    path(
        "products/",
        view.my_products_view,
        name="my_products",
    ),

    # =====================================================
    # IMPORT PRODUCT
    # =====================================================

    path(
        "warehouse/import/<int:product_id>/",
        view.import_product_view,
        name="import_product",
    ),

    # =====================================================
    # WALLET
    # =====================================================

    path(
        "wallet/",
        wallet.wallet_view,
        name="wallet",
    ),

    path(
        "payment_details/",
        wallet.payment_details,
        name="payment_details",
    ),

    path(
        "enter_your_pin/",
        wallet.withdrawal_pin,
        name="withdraw_pin",
    ),

    path(
        "success/",
        wallet.withdrawal_success,
        name="success",
    ),

    # =====================================================
    # STAFF DASHBOARD
    # =====================================================

    path(
        "staff/",
        staff.staff_dashboard_view,
        name="staff_dashboard",
    ),

    # =====================================================
    # STAFF IMPORTS
    # =====================================================

    path(
        "staff/imports/",
        staff.staff_imports_view,
        name="staff_imports",
    ),

    # =====================================================
    # STAFF IMPORT DETAILS
    # =====================================================

    path(
        "staff/imports/<int:product_id>/",
        staff.staff_import_detail_view,
        name="staff_import_detail",
    ),

    # =====================================================
    # APPROVE IMPORT
    # =====================================================

    path(
        "staff/imports/<int:product_id>/approve/",
        staff.approve_import_view,
        name="approve_import",
    ),

    # =====================================================
    # REJECT IMPORT
    # =====================================================

    path(
        "staff/imports/<int:product_id>/reject/",
        staff.reject_import_view,
        name="reject_import",
    ),

    # =====================================================
    # APPROVED IMPORTS
    # =====================================================

    path(
        "staff/approved-imports/",
        staff.approved_imports_view,
        name="approved_imports",
    ),

    # =====================================================
    # PENDING PAYMENT IMPORTS
    # =====================================================

    path(
        "staff/pending-payments/",
        staff.pending_payment_imports_view,
        name="pending_payment_imports",
    ),
    path("staff/product/details", product_detail.product_details_view, name=" ",),
    path("staff/cart_details", product_detail.cart_details_view, name=" ",),
    path("staff/pay_now", product_detail.pay_now_view, name=" ",),

    path('staff/carts/', staff.staff_carts_view, name='staff_carts',),



]