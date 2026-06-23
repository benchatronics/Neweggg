# =========================================================
# cart/views.py
# =========================================================
from django.shortcuts import get_object_or_404, redirect, render

from cart.forms import EditCartItemForm

from cart.services import edit_cart_item
from wallet.models import Wallet

from notifications.services import (
    create_notification,
)

from notifications.services import (
    create_notification,
)

from wallet.models import Transaction

from django.utils import timezone

from django.contrib import messages
from django.db import transaction
from django.utils import timezone

from wallet.models import Wallet
from cart.models import Cart

from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import login_required

from django.shortcuts import (
    get_object_or_404,
    render,
)
from django.contrib.admin.views.decorators import staff_member_required

from django.http import Http404

from django.contrib.auth import get_user_model

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import (
    IsAuthenticated,
)
from rest_framework import status


from cart.models import (
    Cart,
    CartItem,
    SavedItem,
)

from cart.serializers import (

    CartSerializer,

    SavedItemSerializer,

    AddToCartSerializer,

    UpdateCartItemSerializer,

    RemoveCartItemSerializer,

    MoveToWishlistSerializer,

    MoveWishlistToCartSerializer,
)

from cart.services import (

    add_to_cart,

    update_cart_item,

    remove_from_cart,

    clear_cart,

    move_to_wishlist,

    move_wishlist_to_cart,

    notify_customer_cart_ready,
)



from order.services.order_service import (
    create_order_from_cart,
)
from django.contrib.admin.views.decorators import staff_member_required

User = get_user_model()


# =========================================================
# GET USER CART QUERYSET
# =========================================================

def get_user_cart_queryset(
    *,
    user,
):

    # =====================================================
    # ADMIN
    # =====================================================

    if user.is_superuser:

        return Cart.objects.all()

    # =====================================================
    # STAFF
    # =====================================================

    if user.is_staff:

        return Cart.objects.filter(
            assigned_staff=user
        )

    # =====================================================
    # CUSTOMER
    # =====================================================

    return Cart.objects.filter(
        user=user
    )


# =========================================================
# EDIT CART ITEM
# =========================================================
@staff_member_required
@login_required
def edit_cart_item_view(
    request,
    item_id,
):

    from cart.models import CartItem

    item = get_object_or_404(

        CartItem.objects.select_related(
            "cart",
            "store_product",
        ),

        id=item_id,

    )

    if (

        item.cart.assigned_staff
        != request.user

        and

        not request.user.is_superuser

    ):

        raise Http404

    if request.method == "POST":

        form = EditCartItemForm(
            request.POST
        )

        if form.is_valid():

            try:

                edit_cart_item(

                    user=request.user,

                    cart_item_id=item.id,

                    quantity=form.cleaned_data[
                        "quantity"
                    ],

                    size=form.cleaned_data[
                        "size"
                    ],

                    color=form.cleaned_data[
                        "color"
                    ],

                )

                messages.success(

                    request,

                    "Cart item updated successfully."

                )

                return redirect(

                    "cart:staff_cart_detail",

                    item.cart.id,

                )

            except Exception as e:

                messages.error(
                    request,
                    str(e)
                )

    else:

        form = EditCartItemForm(

            initial={

                "quantity": item.quantity,

                "size": item.size,

                "color": item.color,

            }

        )

    return render(

        request,

        "staff/edit_cart_item.html",

        {

            "item": item,

            "form": form,

        },

    )


# =========================================================
# DELETE CART ITEM
# =========================================================
@staff_member_required
@login_required
@transaction.atomic
def delete_cart_item_view(
    request,
    item_id,
):

    if request.method != "POST":
        raise Http404

    item = get_object_or_404(

        CartItem.objects.select_related(
            "cart"
        ),

        id=item_id,

    )

    if (

        item.cart.assigned_staff
        != request.user

        and

        not request.user.is_superuser

    ):

        raise Http404

    cart_id = item.cart.id

    try:

        item.delete()

        messages.success(

            request,

            "Item removed successfully."

        )

    except Exception as e:

        messages.error(
            request,
            str(e)
        )

    return redirect(

        "cart:staff_cart_detail",

        cart_id,

    )

@staff_member_required
@login_required
@transaction.atomic
def delete_cart_view(
    request,
    cart_id,
):

    cart = get_object_or_404(

        Cart,

        id=cart_id,

        assigned_staff=request.user,

    )

    if request.method == "POST":

        cart.delete()

        messages.success(

            request,

            "Cart deleted successfully."

        )

        return redirect(
            "newegg_app:staff_carts"
        )

    return redirect(

        "cart:staff_cart_detail",

        cart.id,

    )

# =========================================================
# ADD TO CART
# =========================================================

class AddToCartAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def post(
        self,
        request
    ):

        print("\n==============================")
        print("ADD TO CART REQUEST STARTED")
        print("==============================")

        print(
            "REQUEST USER =>",
            request.user
        )

        print(
            "RAW REQUEST DATA =>",
            request.data
        )

        serializer = AddToCartSerializer(
            data=request.data
        )

        if not serializer.is_valid():

            print("\n==============================")
            print("SERIALIZER VALIDATION FAILED")
            print("==============================")

            print(
                "SERIALIZER ERRORS =>",
                serializer.errors
            )

            return Response(

                {

                    "success": False,

                    "message": "Validation failed.",

                    "errors": serializer.errors,

                },

                status=status.HTTP_400_BAD_REQUEST

            )

        data = serializer.validated_data

        print(
            "VALIDATED DATA =>",
            data
        )

        # =================================================
        # CUSTOMER
        # =================================================

        customer = request.user

        # =================================================
        # STAFF / ADMIN
        # PRODUCT OWNER IS CUSTOMER
        # =================================================

        if (

            request.user.is_staff

            or

            request.user.is_superuser

        ):

            from newegg_app.warehouse_store_model import (
                StoreProduct
            )

            product = StoreProduct.objects.select_related(

                "store__owner"

            ).get(

                id=data["store_product_id"]

            )

            customer = product.store.owner

            print(
                "CART CUSTOMER =>",
                customer
            )

        # =================================================
        # CUSTOMER PROFILE
        # =================================================

        customer_profile = getattr(

            customer,

            "customer_profile",

            None

        )

        print(
            "CUSTOMER PROFILE =>",
            customer_profile
        )

        assigned_staff = getattr(

            customer_profile,

            "assigned_staff",

            None

        )

        print(
            "ASSIGNED STAFF =>",
            assigned_staff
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

                print(
                    "STAFF VALIDATION FAILED"
                )

                return Response(

                    {

                        "success": False,

                        "message": (

                            "You cannot manage "
                            "this customer cart."

                        ),

                    },

                    status=status.HTTP_403_FORBIDDEN

                )

        try:

            print(
                "STORE PRODUCT ID =>",
                data.get(
                    "store_product_id"
                )
            )

            print(
                "QUANTITY =>",
                data.get(
                    "quantity"
                )
            )

            print(
                "SIZE =>",
                data.get(
                    "size"
                )
            )

            print(
                "COLOR =>",
                data.get(
                    "color"
                )
            )

            cart = add_to_cart(

                user=customer,

                store_product_id=(
                    data["store_product_id"]
                ),

                quantity=data["quantity"],

                size=data.get(
                    "size"
                ),

                color=data.get(
                    "color"
                ),

                created_by=request.user,

                assigned_staff=assigned_staff,

                cart_source=(

                    "admin"

                    if request.user.is_superuser

                    else (

                        "staff"

                        if request.user.is_staff

                        else "customer"

                    )

                ),

            )

            print("\n==============================")
            print("ADD TO CART SUCCESS")
            print("==============================")

            print(
                "CART =>",
                cart
            )

            response_serializer = (
                CartSerializer(cart)
            )

            return Response(

                {

                    "success": True,

                    "message": "Added to cart.",

                    "data": (
                        response_serializer.data
                    ),

                }

            )

        except Exception as e:

            import traceback

            print("\n==============================")
            print("ADD TO CART ERROR")
            print("==============================")

            traceback.print_exc()

            print(
                "ERROR TYPE =>",
                type(e).__name__
            )

            print(
                "ERROR MESSAGE =>",
                str(e)
            )

            return Response(

                {

                    "success": False,

                    "message": str(e),

                    "error_type": (
                        type(e).__name__
                    ),

                },

                status=status.HTTP_400_BAD_REQUEST

            )


# =========================================================
# GET CART
# =========================================================
class CartAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request
    ):

        cart = (

            get_user_cart_queryset(
                user=request.user
            )

            .filter(
                is_active=True
            )

            .prefetch_related(

                'items',

                'items__store_product',

            )

            .first()

        )

        if not cart:

            return Response(

                {

                    'success': True,

                    'data': None,

                }

            )

        serializer = CartSerializer(
            cart
        )

        return Response(

            {

                'success': True,

                'data': serializer.data,

            }

        )


# =========================================================
# UPDATE CART ITEM
# =========================================================

class UpdateCartItemAPIView(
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
            UpdateCartItemSerializer(
                data=request.data
            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        data = serializer.validated_data

        try:

            item = update_cart_item(

                user=request.user,

                cart_item_id=(
                    data['cart_item_id']
                ),

                quantity=data['quantity'],

            )

            if item is None:

                return Response(

                    {

                        'success': True,

                        'message': (
                            'Item removed.'
                        ),

                    }

                )

            return Response(

                {

                    'success': True,

                    'message': (
                        'Cart updated.'
                    ),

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
# REMOVE FROM CART
# =========================================================

class RemoveFromCartAPIView(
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
            RemoveCartItemSerializer(
                data=request.data
            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        data = serializer.validated_data

        try:

            remove_from_cart(

                user=request.user,

                cart_item_id=(
                    data['cart_item_id']
                ),

            )

            return Response(

                {

                    'success': True,

                    'message': (
                        'Removed from cart.'
                    ),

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
# CLEAR CART
# =========================================================

class ClearCartAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def post(
        self,
        request
    ):

        try:

            clear_cart(
                user=request.user
            )

            return Response(

                {

                    'success': True,

                    'message': (
                        'Cart cleared.'
                    ),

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
# CHECKOUT CART
# =========================================================

class CheckoutCartAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def post(
        self,
        request
    ):

        try:

            cart = Cart.objects.select_related(

                'user',

                'store',

                'assigned_staff',

            ).prefetch_related(

                'items',

                'items__store_product',

            ).get(
                user=request.user,
                is_active=True,
            )

        except Cart.DoesNotExist:

            return Response(

                {

                    'success': False,

                    'message': 'Cart not found.',

                },

                status=status.HTTP_404_NOT_FOUND

            )

        # =================================================
        # EMPTY CART
        # =================================================

        if not cart.items.exists():

            return Response(

                {

                    'success': False,

                    'message': 'Cart is empty.',

                },

                status=status.HTTP_400_BAD_REQUEST

            )

        try:

            # =================================================
            # CREATE ORDER
            # =================================================

            order = create_order_from_cart(
                user=request.user
            )

            # =================================================
            # MARK CHECKED OUT
            # =================================================

            cart.mark_checked_out()

            return Response(

                {

                    'success': True,

                    'message': (
                        'Cart checked out successfully.'
                    ),

                    'order_id': str(order.id),

                    'order_number': (
                        order.order_number
                    ),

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
# NOTIFY CUSTOMER
# =========================================================

class NotifyCustomerCartAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def post(
        self,
        request,
        cart_id
    ):

        try:

            cart = (

                get_user_cart_queryset(
                    user=request.user
                )

                .get(id=cart_id)

            )

        except Cart.DoesNotExist:

            return Response(

                {

                    'success': False,

                    'message': 'Cart not found.',

                },

                status=status.HTTP_404_NOT_FOUND

            )

        notify_customer_cart_ready(
            cart=cart
        )

        return Response(

            {

                'success': True,

                'message': (
                    'Customer notified.'
                ),

            }

        )


# =========================================================
# WISHLIST
# =========================================================

class WishlistAPIView(
    APIView
):

    permission_classes = [
        IsAuthenticated
    ]

    def get(
        self,
        request
    ):

        items = (

            SavedItem.objects.filter(
                user=request.user
            )

            .select_related(
                'store_product'
            )

            .order_by(
                '-created_at'
            )

        )

        serializer = SavedItemSerializer(
            items,
            many=True
        )

        return Response(

            {

                'success': True,

                'data': serializer.data,

            }

        )


# =========================================================
# MOVE TO WISHLIST
# =========================================================

class MoveToWishlistAPIView(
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
            MoveToWishlistSerializer(
                data=request.data
            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        data = serializer.validated_data

        try:

            move_to_wishlist(

                user=request.user,

                cart_item_id=(
                    data['cart_item_id']
                ),

            )

            return Response(

                {

                    'success': True,

                    'message': (
                        'Moved to wishlist.'
                    ),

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
# MOVE WISHLIST TO CART
# =========================================================

class MoveWishlistToCartAPIView(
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
            MoveWishlistToCartSerializer(
                data=request.data
            )
        )

        serializer.is_valid(
            raise_exception=True
        )

        data = serializer.validated_data

        try:

            move_wishlist_to_cart(

                user=request.user,

                saved_item_id=(
                    data['saved_item_id']
                ),

            )

            return Response(

                {

                    'success': True,

                    'message': (
                        'Moved to cart.'
                    ),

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

@staff_member_required
@login_required
def staff_cart_detail_view(
    request,
    cart_id
):

    if not request.user.is_staff:

        return redirect(
            "newegg_app:dashboard"
        )

    cart = get_object_or_404(

        Cart.objects.select_related(

            "user",
            "store",
            "assigned_staff",

        ),

        id=cart_id,

        assigned_staff=request.user,

    )

    cart_items = (

        cart.items

        .select_related(
            "store_product"
        )

        .all()

    )

    context = {

        "cart": cart,

        "cart_items": cart_items,

    }
    print("CURRENT USER =>", request.user)
    print("CART =>", cart.id)
    print("ASSIGNED STAFF =>", cart.assigned_staff)
    print("ITEM COUNT =>", cart.items.count())

    for item in cart.items.all():
        print(
        item.store_product.name,
        item.quantity,
        item.customer_price,)

    return render(

        request,

        "staff/cart_details.html",

        context,

    )

@staff_member_required
@login_required
@transaction.atomic
def purchase_for_customer_view(
    request,
    cart_id
):

    cart = get_object_or_404(

        Cart,

        id=cart_id,

        assigned_staff=request.user,

    )

    # =====================================================
    # ALREADY PROCESSED
    # =====================================================

    if cart.status != "active":

        messages.error(

            request,

            "This cart has already been processed."

        )

        return redirect(

            "cart:staff_cart_detail",

            cart.id,

        )

    # =====================================================
    # DELIVERY ADDRESS REQUIRED
    # =====================================================

    if not cart.shipping_address:
        messages.error(
            request,

        (
            "Please add a delivery address "
            "for this customer before "
            "purchasing products."
        )

    )

        return redirect(
            "cart:staff_cart_detail",

        cart.id,

    )

    # =====================================================
    # GET STAFF WALLET
    # =====================================================

    wallet = (

        Wallet.objects

        .select_for_update()

        .get(

            user=request.user

        )

    )

    # =====================================================
    # CHECK BALANCE
    # =====================================================

    if (

        wallet.available_balance

        <

        cart.total_staff_cost

    ):

        messages.error(

            request,

            "Insufficient wallet balance."

        )

        return redirect(

            "cart:staff_cart_detail",

            cart.id,

        )

    # =====================================================
    # DEDUCT WALLET
    # =====================================================

    wallet.balance_usd -= (

        cart.total_staff_cost

    )

    wallet.save(

        update_fields=[

            "balance_usd",

            "updated_at",

        ]

    )

    Transaction.objects.create(
        user=request.user,
        transaction_type="staff_purchase",
        status="completed",
        crypto_type="USDT",
        display_currency="USD",
        display_amount=cart.total_staff_cost,
        amount_usd=cart.total_staff_cost,
        crypto_amount=0,
        exchange_rate=1,
        wallet_address="ORDER",
        note=f"Purchased goods for customer #{cart.user.username}",
    )

    # =====================================================
    # AUTO NOTIFY CUSTOMER
    # =====================================================

    create_notification(

        user=cart.user,

        notification_type="payment_required",

        title="Products Purchased",

        message=(

            f"Hello {cart.user.username},\n\n"

            f"Your assigned staff has "

            f"successfully purchased "

            f"products on your behalf.\n\n"

            f"Amount Due: "

            f"${cart.customer_total}\n\n"

            f"Please login to your account "

            f"and complete payment."

        ),

        send_email=True,

    )

    # =====================================================
    # MARK AS NOTIFIED
    # =====================================================

    cart.status = "customer_notified"

    cart.staff_paid_at = timezone.now()

    cart.is_customer_notified = True

    cart.customer_notified_at = timezone.now()

    cart.save(

        update_fields=[

            "status",

            "staff_paid_at",

            "is_customer_notified",

            "customer_notified_at",

        ]

    )

    # =====================================================
    # SUCCESS
    # =====================================================

    messages.success(

        request,

        "Purchase completed and customer notified successfully."

    )

    return redirect(

        "cart:purchase-success",

        cart.id,

    )


@login_required
def purchase_success_view(
    request,
    cart_id
):

    cart = get_object_or_404(

        Cart.objects.select_related(

            "user",
            "assigned_staff",

        ),

        id=cart_id,

        assigned_staff=request.user,

    )

    return render(

        request,

        "staff/purchase_success.html",

        {

            "cart": cart,

            "cart_items": cart.items.all(),

        },

    )



@login_required
@transaction.atomic
def notify_customer_view(
    request,
    cart_id
):

    cart = get_object_or_404(

        Cart,

        id=cart_id,

        assigned_staff=request.user,

    )

    if cart.status != "staff_paid":

        messages.error(

            request,

            "Cart has not been purchased yet."

        )

        return redirect(

            "cart:purchase-success",

            cart.id,

        )

    create_notification(

        user=cart.user,

        notification_type="payment_required",

        title="Products Purchased",

        message=(

            f"Hello {cart.user.username},\n\n"

            f"Your assigned staff has "

            f"successfully purchased "

            f"products on your behalf.\n\n"

            f"Amount Due: "

            f"${cart.customer_total}\n\n"

            f"Please login to your account "

            f"and complete payment."

        ),

        send_email=True,

    )

    cart.status = "customer_notified"

    cart.is_customer_notified = True

    cart.customer_notified_at = timezone.now()

    cart.save(

        update_fields=[

            "status",

            "is_customer_notified",

            "customer_notified_at",

        ]

    )

    messages.success(

        request,

        "Customer notified successfully."

    )

    return redirect(

        "cart:purchase-success",

        cart.id,

    )