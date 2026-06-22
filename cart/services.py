# =========================================================
# cart/services.py
# =========================================================

from decimal import Decimal

from django.db import transaction

from cart.models import (
    Cart,
    CartItem,
    SavedItem,
)

from notifications.models import (
    Notification,
)

from newegg_app.warehouse_store_model import (
    StoreProduct,
)


# =========================================================
# GET OR CREATE CART
# =========================================================

def get_or_create_cart(
    *,
    user,
    store,
    created_by=None,
    assigned_staff=None,
    cart_source='staff',
):

    # =====================================================
    # SAFE CUSTOMER PROFILE
    # =====================================================

    customer_profile = getattr(
        user,
        'customer_profile',
        None
    )

    # =====================================================
    # AUTO ASSIGN STAFF
    # =====================================================

    if not assigned_staff:

        assigned_staff = getattr(
            customer_profile,
            'assigned_staff',
            None
        )

    # =====================================================
    # GET OR CREATE
    # =====================================================

    cart = Cart.objects.filter(
        user=user,
        is_active=True,).first()
    if not cart:
        cart = Cart.objects.create(

        user=user,

        store=store,

        created_by=created_by,

        assigned_staff=assigned_staff,

        cart_source=cart_source,

        status='active',

        is_active=True,
        )

    # =====================================================
    # SYNC ASSIGNED STAFF
    # =====================================================

    if assigned_staff and cart.assigned_staff != assigned_staff:
        cart.assigned_staff = assigned_staff

        cart.save( update_fields=[
            "assigned_staff"
        ]
    )

    # =====================================================
    # ENSURE SAME STORE
    # =====================================================

    if cart.store != store:

        cart.clear()

        cart.store = store

        cart.created_by = created_by

        cart.assigned_staff = assigned_staff

        cart.cart_source = cart_source

        cart.save()

    return cart


# =========================================================
# ADD TO CART
# =========================================================

@transaction.atomic
def add_to_cart(

    *,
    user,

    store_product_id,

    quantity=1,

    size=None,

    color=None,

    created_by=None,

    assigned_staff=None,

    cart_source='staff',

):

    # =====================================================
    # GET PRODUCT
    # =====================================================

    try:

        product = (

            StoreProduct.objects

            .select_related(
                'store'
            )

            .get(

                id=store_product_id,

                is_active=True,

            )

        )

    except StoreProduct.DoesNotExist:

        raise Exception(
            'Product not found.'
        )

    # =====================================================
    # PRODUCT VALIDATION
    # =====================================================

    if not product.is_active:

        raise Exception(
            'Product unavailable.'
        )

    # =====================================================
    # STAFF VALIDATION
    # =====================================================

    if (

        assigned_staff

        and

        product.assigned_staff

        and

        product.assigned_staff
        != assigned_staff

    ):

        raise Exception(

            f'{product.name} '

            f'does not belong to '

            f'this staff account.'

        )

    # =====================================================
    # STOCK VALIDATION
    # =====================================================

    if quantity > product.stock:

        raise Exception(

            f'{product.name} '

            f'only has '

            f'{product.stock} '

            f'items left.'

        )

    # =====================================================
    # GET CART
    # =====================================================

    cart = get_or_create_cart(

        user=user,

        store=product.store,

        created_by=created_by,

        assigned_staff=assigned_staff,

        cart_source=cart_source,

    )

    # =====================================================
    # CREATE ITEM
    # =====================================================


    # =====================================================
    # CREATE ITEM
    # =====================================================

    item, created = CartItem.objects.get_or_create(

    cart=cart,

    store_product=product,

    size=size,

    color=color,

    defaults={

        'quantity': quantity,

        'staff_cost': product.price,

        'profit': product.estimated_profit,

        'customer_price': product.customer_price,
        }
        )

    # =====================================================
    # UPDATE EXISTING ITEM
    # =====================================================

    if not created:

        new_quantity = (
            item.quantity + quantity
        )

        if new_quantity > product.stock:

            raise Exception(

                f'{product.name} '

                f'only has '

                f'{product.stock} '

                f'items left.'

            )

        item.quantity = new_quantity

        item.staff_cost = ( product.price )
        item.profit = ( product.estimated_profit )
        item.customer_price = ( product.customer_price )
        item.save()

    # =====================================================
    # UPDATE TOTALS
    # =====================================================

    cart.calculate_totals()

    return cart


# =========================================================
# UPDATE CART ITEM
# =========================================================

@transaction.atomic
def update_cart_item(

    *,
    user,

    cart_item_id,

    quantity,

):

    item = CartItem.objects.select_related(

        'cart',

        'store_product',

    ).get(
        id=cart_item_id
    )

    cart = item.cart

    # =====================================================
    # PERMISSION CHECK
    # =====================================================

    if (

        user != cart.user

        and

        user != cart.assigned_staff

        and

        not user.is_superuser

    ):

        raise Exception(
            'Permission denied.'
        )

    # =====================================================
    # REMOVE ITEM
    # =====================================================

    if quantity <= 0:

        item.delete()

        cart.calculate_totals()

        return None

    # =====================================================
    # STOCK VALIDATION
    # =====================================================

    if quantity > item.store_product.stock:

        raise Exception(

            f'{item.store_product.name} '

            f'only has '

            f'{item.store_product.stock} '

            f'items left.'

        )

    item.quantity = quantity

    item.save()

    cart.calculate_totals()

    return item

# =========================================================
# EDIT CART ITEM
# =========================================================

@transaction.atomic
def edit_cart_item(
    *,
    user,
    cart_item_id,
    quantity,
    size=None,
    color=None,
):

    item = CartItem.objects.select_related(
        "cart",
        "store_product",
    ).get(
        id=cart_item_id
    )

    cart = item.cart

    # =====================================================
    # PERMISSION CHECK
    # =====================================================

    if (

        user != cart.user

        and

        user != cart.assigned_staff

        and

        not user.is_superuser

    ):

        raise Exception(
            "Permission denied."
        )

    # =====================================================
    # STOCK VALIDATION
    # =====================================================

    if quantity > item.store_product.stock:

        raise Exception(

            f"{item.store_product.name} "

            f"only has "

            f"{item.store_product.stock} "

            f"items left."

        )

    item.quantity = quantity

    item.size = size

    item.color = color

    item.save()

    cart.calculate_totals()

    return item



# =========================================================
# REMOVE FROM CART
# =========================================================

@transaction.atomic
def remove_from_cart(

    *,
    user,

    cart_item_id,

):

    item = CartItem.objects.select_related(
        'cart'
    ).get(
        id=cart_item_id
    )

    cart = item.cart

    # =====================================================
    # PERMISSION CHECK
    # =====================================================

    if (

        user != cart.user

        and

        user != cart.assigned_staff

        and

        not user.is_superuser

    ):

        raise Exception(
            'Permission denied.'
        )

    item.delete()

    cart.calculate_totals()

    return True


# =========================================================
# CLEAR CART
# =========================================================

@transaction.atomic
def clear_cart(
    *,
    user,
):

    try:

        cart = Cart.objects.get(
            user=user,
            is_active=True,
        )

    except Cart.DoesNotExist:

        return

    # =====================================================
    # PERMISSION CHECK
    # =====================================================

    if (

        user != cart.user

        and

        user != cart.assigned_staff

        and

        not user.is_superuser

    ):

        raise Exception(
            'Permission denied.'
        )

    cart.clear()


# =========================================================
# NOTIFY CUSTOMER
# =========================================================

@transaction.atomic
def notify_customer_cart_ready(
    *,
    cart,
):

    Notification.objects.create(

        user=cart.user,

        notification_type='order',

        title='Cart Ready',

        message=(

            'Products have been added '

            'to your cart. '

            'You can now proceed '

            'with payment.'

        )

    )

    cart.mark_customer_notified()

    return True


# =========================================================
# MOVE TO WISHLIST
# =========================================================

@transaction.atomic
def move_to_wishlist(

    *,
    user,

    cart_item_id,

):

    item = CartItem.objects.select_related(

        'cart',

        'store_product',

    ).get(
        id=cart_item_id
    )

    cart = item.cart

    # =====================================================
    # PERMISSION CHECK
    # =====================================================

    if (

        user != cart.user

        and

        user != cart.assigned_staff

        and

        not user.is_superuser

    ):

        raise Exception(
            'Permission denied.'
        )

    SavedItem.objects.get_or_create(

        user=cart.user,

        store_product=item.store_product,

    )

    item.delete()

    cart.calculate_totals()

    return True


# =========================================================
# MOVE WISHLIST TO CART
# =========================================================

@transaction.atomic
def move_wishlist_to_cart(

    *,
    user,

    saved_item_id,

):

    saved_item = SavedItem.objects.select_related(
        'store_product'
    ).get(

        id=saved_item_id,

        user=user,

    )

    assigned_staff = getattr(

        getattr(
            user,
            'customer_profile',
            None
        ),

        'assigned_staff',

        None

    )

    add_to_cart(

        user=user,

        store_product_id=(
            saved_item.store_product.id
        ),

        quantity=1,

        assigned_staff=assigned_staff,

    )

    saved_item.delete()

    return True


# =========================================================
# GET CART SUMMARY
# =========================================================

def get_cart_summary(
    *,
    user,
):

    cart = Cart.objects.prefetch_related(
        'items'
    ).filter(
        user=user,
        is_active=True,
    ).first()

    if not cart:

        return {

            'total_staff_cost': Decimal('0.00'),

            'total_profit': Decimal('0.00'),

            'customer_total': Decimal('0.00'),

            'total_quantity': 0,

            'total_items': 0,

        }

    return {

        'total_staff_cost': (
            cart.total_staff_cost
        ),

        'total_profit': (
            cart.total_profit
        ),

        'customer_total': (
            cart.customer_total
        ),

        'total_quantity': (
            cart.total_quantity
        ),

        'total_items': (
            cart.total_items
        ),

        'assigned_staff': (
            cart.assigned_staff.id
            if cart.assigned_staff
            else None
        ),

        'cart_source': (
            cart.cart_source
        ),

    }
