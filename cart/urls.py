# =========================================================
# CART URLS
# cart/urls.py
# =========================================================
from order.services.order_service import (
    create_order_from_cart,
)
from . import views

from order.models import Order

from django.urls import path

from cart.views import (

    CheckoutCartAPIView,

    CartAPIView,

    AddToCartAPIView,

    UpdateCartItemAPIView,

    RemoveFromCartAPIView,

    ClearCartAPIView,

    WishlistAPIView,

    MoveToWishlistAPIView,

    MoveWishlistToCartAPIView,

    NotifyCustomerCartAPIView,

)


app_name = 'cart'


urlpatterns = [

    # =====================================================
    # GET CART
    # =====================================================

    path(

        '',

        CartAPIView.as_view(),

        name='cart',

    ),

    # =====================================================
    # ADD TO CART
    # =====================================================

    path(

        'add/',

        AddToCartAPIView.as_view(),

        name='add-to-cart',

    ),

    path(
    "cart/<uuid:cart_id>/delete/",
    views.delete_cart_view,
    name="delete-cart",
    ),

    path(
    "item/<uuid:item_id>/edit/",
    views.edit_cart_item_view,
    name="edit-cart-item",
    ),

    path(
    "item/<uuid:item_id>/delete/",
    views.delete_cart_item_view,
    name="delete-cart-item",
    ),

    # =====================================================
    # NOTIFY CUSTOMER CART READY
    # =====================================================

    path(

        'notify/<uuid:cart_id>/',

        NotifyCustomerCartAPIView.as_view(),

        name='notify-customer-cart',

    ),

    # =====================================================
    # UPDATE CART ITEM
    # =====================================================

    path(

        'update/',

        UpdateCartItemAPIView.as_view(),

        name='update-cart-item',

    ),

    # =====================================================
    # REMOVE FROM CART
    # =====================================================

    path(

        'remove/',

        RemoveFromCartAPIView.as_view(),

        name='remove-from-cart',

    ),

    # =====================================================
    # CLEAR CART
    # =====================================================

    path(

        'clear/',

        ClearCartAPIView.as_view(),

        name='clear-cart',

    ),

    # =====================================================
    # CHECKOUT CART
    # =====================================================

    path(

    'checkout/',

    CheckoutCartAPIView.as_view(),

    name='checkout-cart',

    ),

    # =====================================================
    # WISHLIST
    # =====================================================

    path(

        'wishlist/',

        WishlistAPIView.as_view(),

        name='wishlist',

    ),

    # =====================================================
    # MOVE TO WISHLIST
    # =====================================================

    path(

        'move-to-wishlist/',

        MoveToWishlistAPIView.as_view(),

        name='move-to-wishlist',

    ),

    # =====================================================
    # MOVE WISHLIST TO CART
    # =====================================================

    path(

        'move-to-cart/',

        MoveWishlistToCartAPIView.as_view(),

        name='move-wishlist-to-cart',

    ),

    # =====================================================
    # View cart item
    # =====================================================

    path(
    "staff/carts/<uuid:cart_id>/",
    views.staff_cart_detail_view,
    name="staff_cart_detail",),

    path(
    "cart/<uuid:cart_id>/purchase/",
    views.purchase_for_customer_view,
    name="purchase-for-customer",),

    path(
    "cart/<uuid:cart_id>/success/",
    views.purchase_success_view,
    name="purchase-success",
),

path(
    "cart/<uuid:cart_id>/notify/",
    views.notify_customer_view,
    name="notify-customer",
),



]