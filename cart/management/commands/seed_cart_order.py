import random
import uuid

from decimal import Decimal

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.utils import timezone

from cart.models import (
    Cart,
    CartItem,
    SavedItem,
)

from order.models import (
    Order,
    OrderItem,
    OrderPayment,
    OrderTimeline,
    PurchasePINSession,
)

from newegg_app.models import (
    Store,
    StoreProduct,
)


User = get_user_model()


class Command(BaseCommand):

    help = 'Seed cart and order data'

    def handle(self, *args, **kwargs):

        users = User.objects.all()

        stores = Store.objects.all()

        products = StoreProduct.objects.all()

        if not users.exists():

            self.stdout.write(
                self.style.ERROR(
                    'No users found'
                )
            )

            return

        if not stores.exists():

            self.stdout.write(
                self.style.ERROR(
                    'No stores found'
                )
            )

            return

        if not products.exists():

            self.stdout.write(
                self.style.ERROR(
                    'No products found'
                )
            )

            return

        # =================================================
        # CREATE CARTS
        # =================================================

        for user in users:

            store = random.choice(stores)

            cart, created = Cart.objects.get_or_create(

                user=user,

                defaults={

                    'store': store,

                }

            )

            selected_products = random.sample(

                list(products),

                min(3, products.count())

            )

            for product in selected_products:

                quantity = random.randint(1, 5)

                CartItem.objects.get_or_create(

                    cart=cart,

                    store_product=product,

                    size=random.choice(
                        ['S', 'M', 'L', 'XL']
                    ),

                    color=random.choice(
                        ['Black', 'White', 'Blue']
                    ),

                    defaults={

                        'quantity': quantity,

                        'unit_price': product.price,

                    }

                )

                SavedItem.objects.get_or_create(

                    user=user,

                    store_product=product,

                )

            cart.calculate_totals()

        self.stdout.write(

            self.style.SUCCESS(
                'Carts seeded successfully'
            )

        )

        # =================================================
        # CREATE ORDERS
        # =================================================

        for user in users:

            store = random.choice(stores)

            order = Order.objects.create(

                user=user,

                store=store,

                customer_name=(
                    user.get_full_name()
                    or user.username
                ),

                customer_email=user.email,

                customer_phone='08000000000',

                shipping_address='123 Demo Street',

                shipping_city='Lagos',

                shipping_state='Lagos',

                shipping_country='Nigeria',

                shipping_postal_code='100001',

                payment_method='wallet',

                status='pending',

                payment_status='unpaid',

            )

            selected_products = random.sample(

                list(products),

                min(3, products.count())

            )

            subtotal = Decimal('0.00')

            purchase_total = Decimal('0.00')

            for product in selected_products:

                quantity = random.randint(1, 3)

                unit_price = product.price

                purchase_price = (
                    unit_price * Decimal('0.70')
                )

                total_price = (
                    unit_price * quantity
                )

                total_purchase = (
                    purchase_price * quantity
                )

                OrderItem.objects.create(

                    order=order,

                    store_product=product,

                    product_name=product.name,

                    product_image=product.image,

                    product_description=(
                        getattr(
                            product,
                            'description',
                            ''
                        )
                    ),

                    product_category=str(
                        getattr(
                            product,
                            'category',
                            ''
                        )
                    ),

                    quantity=quantity,

                    size=random.choice(
                        ['S', 'M', 'L']
                    ),

                    color=random.choice(
                        ['Black', 'White']
                    ),

                    unit_price=unit_price,

                    purchase_price=purchase_price,

                )

                subtotal += total_price

                purchase_total += total_purchase

            order.subtotal = subtotal

            order.purchase_amount = (
                purchase_total
            )

            order.tax = Decimal('5.00')

            order.shipping_fee = Decimal('10.00')

            order.total_charge = (

                subtotal +

                order.tax +

                order.shipping_fee

            )

            order.buyer_paid = (
                order.total_charge
            )

            order.profit = (
                subtotal - purchase_total
            )

            order.save()

            # =============================================
            # PAYMENT
            # =============================================

            OrderPayment.objects.create(

                order=order,

                payment_method='wallet',

                status='paid',

                amount=order.total_charge,

                reference=(
                    f"PAY-"
                    f"{uuid.uuid4().hex[:10]}"
                ),

                paid_at=timezone.now(),

            )

            # =============================================
            # TIMELINE
            # =============================================

            OrderTimeline.objects.create(

                order=order,

                status='pending',

                note='Order created',

                created_by=user,

            )

            OrderTimeline.objects.create(

                order=order,

                status='processing',

                note='Processing order',

                created_by=user,

            )

            # =============================================
            # PIN SESSION
            # =============================================

            PurchasePINSession.objects.create(

                order=order,

                user=user,

                is_verified=True,

                verified_at=timezone.now(),

            )

        self.stdout.write(

            self.style.SUCCESS(
                'Orders seeded successfully'
            )

        )