# =========================================================
# order/services/order_service.py
# =========================================================

from decimal import Decimal

from django.db import transaction
from django.utils import timezone

from order.utils import generate_order_number

from order.models import (
    Order,
    OrderItem,
    OrderPayment,
)

from cart.models import (
    Cart,
)

from wallet.models import (
    Transaction,
    Notification,
)

from newegg_app.warehouse_store_model import (
    StoreProduct,
)

from order.services.receipt_service import (
    generate_order_receipt,
)

from seller_wallet.services import (
    credit_store_earning,
    release_store_earning,
)


# =========================================================
# CREATE ORDER
# =========================================================

@transaction.atomic
def create_order(
    *,
    user,
    store,
    items,
    created_by=None,
    assigned_staff=None,
    order_source='staff',
    payment_method='wallet',
    shipping_address='',
    shipping_city='',
    shipping_state='',
    shipping_country='',
    shipping_postal_code='',
    tax=Decimal('0.00'),
    shipping_fee=Decimal('0.00'),
):

    # =====================================================
    # CUSTOMER PROFILE
    # =====================================================

    customer_profile = getattr(
        user,
        'customer_profile',
        None
    )

    # =====================================================
    # AUTO ASSIGN STAFF
    # =====================================================

    if (

        not assigned_staff

        and customer_profile

    ):

        assigned_staff = getattr(
            customer_profile,
            'assigned_staff',
            None
        )

    # =====================================================
    # CREATE ORDER
    # =====================================================

    order = Order.objects.create(

        order_number=generate_order_number(),

        user=user,

        store=store,

        created_by=created_by,

        assigned_staff=assigned_staff,

        order_source=order_source,

        payment_method=payment_method,

        customer_name=(

            getattr(
                customer_profile,
                'legal_name',
                ''
            )

            or str(user)

        ),

        customer_email=user.email,

        customer_phone=(

            getattr(
                customer_profile,
                'phone',
                ''
            )

        ),

        shipping_address=shipping_address,

        shipping_city=shipping_city,

        shipping_state=shipping_state,

        shipping_country=shipping_country,

        shipping_postal_code=shipping_postal_code,

        tax=tax,

        shipping_fee=shipping_fee,

    )

    subtotal = Decimal('0.00')

    purchase_amount = Decimal('0.00')

    # =====================================================
    # CREATE ORDER ITEMS
    # =====================================================

    for item in items:

        store_product = (

            StoreProduct.objects

            .select_related(
                'warehouse_product'
            )

            .get(
                id=item['store_product_id']
            )

        )

        quantity = int(
            item.get('quantity', 1)
        )

        # =================================================
        # STAFF VALIDATION
        # =================================================

        if (

            assigned_staff

            and

            store_product.assigned_staff

            and

            store_product.assigned_staff
            != assigned_staff

        ):

            raise Exception(

                f'{store_product.name} '
                f'does not belong to '
                f'this staff account.'

            )

        # =================================================
        # PRODUCT VALIDATION
        # =================================================

        if not store_product.is_active:

            raise Exception(

                f'{store_product.name} '
                f'is unavailable.'

            )

        # =================================================
        # STOCK VALIDATION
        # =================================================

        if quantity > store_product.stock:

            raise Exception(

                f'{store_product.name} '
                f'has only '
                f'{store_product.stock} '
                f'items remaining.'

            )

        unit_price = store_product.price

        purchase_price = (

            store_product
            .warehouse_product
            .price

        )

        total_price = (
            unit_price * quantity
        )

        total_purchase = (
            purchase_price * quantity
        )

        subtotal += total_price

        purchase_amount += total_purchase

        # =================================================
        # CREATE ORDER ITEM
        # =================================================

        OrderItem.objects.create(

            order=order,

            store_product=store_product,

            product_name=store_product.name,

            product_image=store_product.image,

            product_description=(
                store_product.description
            ),

            product_category=(

                store_product.category.name

                if store_product.category
                else ''

            ),

            size=item.get('size'),

            color=item.get('color'),

            quantity=quantity,

            unit_price=unit_price,

            purchase_price=purchase_price,

        )

    # =====================================================
    # TOTALS
    # =====================================================

    profit = subtotal - purchase_amount

    total_charge = (

        subtotal
        + tax
        + shipping_fee

    )

    order.subtotal = subtotal

    order.purchase_amount = purchase_amount

    order.profit = profit

    order.total_charge = total_charge

    order.buyer_paid = total_charge

    order.save()

    # =====================================================
    # CREATE PAYMENT
    # =====================================================

    OrderPayment.objects.create(

        order=order,

        payment_method=payment_method,

        amount=total_charge,

    )

    # =====================================================
    # TIMELINE
    # =====================================================

    order.timeline.create(

        status='pending',

        note='Order created successfully.',

        created_by=created_by,

    )

    # =====================================================
    # CUSTOMER NOTIFICATION
    # =====================================================

    Notification.objects.create(

        user=user,

        notification_type='order',

        title='New Order Created',

        message=(

            f'A new order '
            f'{order.order_number} '
            f'has been created '
            f'for you.'

        )

    )

    order.mark_customer_notified()

    return order


# =========================================================
# VERIFY ORDER PIN
# =========================================================

@transaction.atomic
def verify_order_pin(
    *,
    order,
    raw_pin,
):

    user = order.user

    wallet = user.wallet

    pin_obj = getattr(
        user,
        'withdrawal_pin',
        None
    )

    # =====================================================
    # PIN CHECK
    # =====================================================

    if not pin_obj:

        raise Exception(
            'Withdrawal PIN not set.'
        )

    # =====================================================
    # VERIFY PIN
    # =====================================================

    valid = pin_obj.verify_pin(
        raw_pin
    )

    if not valid:

        raise Exception(
            'Invalid PIN.'
        )

    # =====================================================
    # BALANCE CHECK
    # =====================================================

    if wallet.available_balance < (

        order.total_charge

    ):

        raise Exception(
            'Insufficient balance.'
        )

    # =====================================================
    # LOCK FUNDS
    # =====================================================

    wallet.locked_balance_usd += (
        order.total_charge
    )

    wallet.save()

    # =====================================================
    # UPDATE ORDER
    # =====================================================

    order.status = 'pin_verified'

    order.save()

    # =====================================================
    # TIMELINE
    # =====================================================

    order.timeline.create(

        status='pin_verified',

        note='Purchase PIN verified.'

    )

    return True


# =========================================================
# PAY ORDER
# =========================================================

@transaction.atomic
def pay_order(
    *,
    order,
):

    # =====================================================
    # ALREADY PAID
    # =====================================================

    if order.is_paid:

        raise Exception(
            'Order already paid.'
        )

    # =====================================================
    # VALID STATUS
    # =====================================================

    if order.status not in [

        'pending',

        'pin_verified',

    ]:

        raise Exception(
            'Invalid order state.'
        )

    # =====================================================
    # PAYMENT STATUS
    # =====================================================

    if order.payment_status == 'paid':

        raise Exception(
            'Order already paid.'
        )

    # =====================================================
    # ACCOUNT LOCK
    # =====================================================

    profile = getattr(
        order.user,
        'customer_profile',
        None
    )

    if (

        profile

        and

        profile.withdrawals_locked

    ):

        raise Exception(
            'Payments temporarily disabled.'
        )

    wallet = order.user.wallet

    amount = order.total_charge

    # =====================================================
    # BALANCE CHECK
    # =====================================================

    if wallet.available_balance < amount:

        raise Exception(
            'Insufficient wallet balance.'
        )

    # =====================================================
    # CREATE TRANSACTION
    # =====================================================

    tx = Transaction.objects.create(

        user=order.user,

        transaction_type='withdrawal',

        status='completed',

        crypto_type='USDT',

        display_currency='USD',

        display_amount=amount,

        amount_usd=amount,

        crypto_amount=amount,

        exchange_rate=Decimal('1.00'),

        wallet_address='ORDER_PAYMENT',

        completed_at=timezone.now(),

        note=(

            f'Payment for order '
            f'{order.order_number}'

        )

    )

    # =====================================================
    # DEDUCT WALLET
    # =====================================================

    wallet.locked_balance_usd -= amount

    if wallet.locked_balance_usd < 0:

        wallet.locked_balance_usd = (
            Decimal('0.00')
        )

    wallet.balance_usd -= amount

    if wallet.balance_usd < 0:

        wallet.balance_usd = (
            Decimal('0.00')
        )

    wallet.save()

    # =====================================================
    # UPDATE PAYMENT
    # =====================================================

    payment = order.payment

    payment.status = 'paid'

    payment.paid_at = timezone.now()

    payment.save()

    # =====================================================
    # UPDATE ORDER
    # =====================================================

    order.wallet_transaction = tx

    order.payment_status = 'paid'

    order.status = 'purchased'

    order.is_paid = True

    order.is_purchased = True

    order.purchased_at = timezone.now()

    order.save()

    # =====================================================
    # DEDUCT STOCK
    # =====================================================

    for item in order.items.select_related(
        'store_product'
    ):

        product = item.store_product

        if product.stock < item.quantity:

            raise Exception(
                f'{product.name} out of stock.'
            )

        product.stock -= item.quantity

        product.sales_count += (
            item.quantity
        )

        product.save(

            update_fields=[

                'stock',

                'sales_count',

            ]

        )

    # =====================================================
    # CREDIT STORE
    # =====================================================

    credit_store_earning(
        order=order
    )

    # =====================================================
    # GENERATE RECEIPT
    # =====================================================

    generate_order_receipt(
        order=order
    )

    # =====================================================
    # TIMELINE
    # =====================================================

    order.timeline.create(

        status='purchased',

        note='Order purchased successfully.'

    )

    # =====================================================
    # CUSTOMER NOTIFICATION
    # =====================================================

    Notification.objects.create(

        user=order.user,

        notification_type='system',

        title='Order Purchased',

        message=(

            f'Your order '
            f'{order.order_number} '
            f'was purchased successfully.'

        )

    )

    return order


# =========================================================
# COMPLETE ORDER
# =========================================================

@transaction.atomic
def complete_order(
    *,
    order,
):

    # =====================================================
    # VALIDATE STATUS
    # =====================================================

    if order.status != 'purchased':

        raise Exception(
            'Only purchased orders can be completed.'
        )

    if order.is_completed:

        raise Exception(
            'Order already completed.'
        )

    # =====================================================
    # UPDATE ORDER
    # =====================================================

    order.status = 'completed'

    order.is_completed = True

    order.completed_at = timezone.now()

    order.save()

    # =====================================================
    # RELEASE STORE FUNDS
    # =====================================================

    release_store_earning(
        order=order
    )

    # =====================================================
    # TIMELINE
    # =====================================================

    order.timeline.create(

        status='completed',

        note='Order completed successfully.'

    )

    # =====================================================
    # CUSTOMER NOTIFICATION
    # =====================================================

    Notification.objects.create(

        user=order.user,

        notification_type='system',

        title='Order Completed',

        message=(

            f'Your order '
            f'{order.order_number} '
            f'has been completed.'

        )

    )

    return order


# =========================================================
# CREATE ORDER FROM CART
# =========================================================

@transaction.atomic
def create_order_from_cart(
    *,
    user,
    payment_method='wallet',
    shipping_address='',
    shipping_city='',
    shipping_state='',
    shipping_country='',
    shipping_postal_code='',
    tax=Decimal('0.00'),
    shipping_fee=Decimal('0.00'),
):

    try:

        cart = Cart.objects.prefetch_related(

            'items',

            'items__store_product',

            'items__store_product__warehouse_product',

        ).get(

            user=user,

            is_active=True,

            status='active',

        )

    except Cart.DoesNotExist:

        raise Exception(
            'Cart is empty.'
        )

    # =====================================================
    # EMPTY CART
    # =====================================================

    if not cart.items.exists():

        raise Exception(
            'Cart has no items.'
        )

    # =====================================================
    # VALIDATE STOCK
    # =====================================================

    for item in cart.items.all():

        product = item.store_product

        if not product.is_active:

            raise Exception(

                f'{product.name} '
                f'is unavailable.'

            )

        if item.quantity > product.stock:

            raise Exception(

                f'{product.name} '
                f'only has '
                f'{product.stock} '
                f'items remaining.'

            )

    # =====================================================
    # PREPARE ITEMS
    # =====================================================

    items_data = []

    for item in cart.items.all():

        items_data.append({

            'store_product_id': (
                item.store_product.id
            ),

            'quantity': item.quantity,

            'size': item.size,

            'color': item.color,

        })

    # =====================================================
    # CREATE ORDER
    # =====================================================

    order = create_order(

        user=user,

        store=cart.store,

        items=items_data,

        created_by=cart.created_by,

        assigned_staff=cart.assigned_staff,

        order_source=cart.cart_source,

        payment_method=payment_method,

        shipping_address=shipping_address,

        shipping_city=shipping_city,

        shipping_state=shipping_state,

        shipping_country=shipping_country,

        shipping_postal_code=shipping_postal_code,

        tax=tax,

        shipping_fee=shipping_fee,

    )

    # =====================================================
    # MARK CHECKED OUT
    # =====================================================

    cart.mark_checked_out()

    # =====================================================
    # CLEAR CART
    # =====================================================

    cart.clear()

    # =====================================================
    # TIMELINE
    # =====================================================

    order.timeline.create(

        status='pending',

        note='Order created from cart.'

    )

    return order