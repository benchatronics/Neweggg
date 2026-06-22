# =========================================================
# order/serializers.py
# =========================================================

from django.contrib.auth import get_user_model

from rest_framework import serializers

from order.models import (
    Order,
    OrderItem,
    OrderPayment,
    OrderTimeline,
)

from newegg_app.warehouse_store_model import (
    Store,
    StoreProduct,
)

User = get_user_model()


# =========================================================
# ORDER ITEM CREATE SERIALIZER
# =========================================================

class CreateOrderItemSerializer(
    serializers.Serializer
):

    store_product_id = serializers.UUIDField()

    quantity = serializers.IntegerField(
        min_value=1
    )

    size = serializers.CharField(
        required=False,
        allow_blank=True
    )

    color = serializers.CharField(
        required=False,
        allow_blank=True
    )

    # =====================================================
    # VALIDATE PRODUCT
    # =====================================================

    def validate_store_product_id(
        self,
        value
    ):

        exists = StoreProduct.objects.filter(

            id=value,

            is_active=True,

            status__in=[

                StoreProduct.STATUS_APPROVED,

                StoreProduct.STATUS_PAID,

                StoreProduct.STATUS_PROCESSING,

                StoreProduct.STATUS_PURCHASED,

                StoreProduct.STATUS_SHIPPED,

                StoreProduct.STATUS_COMPLETED,

            ]

        ).exists()

        if not exists:

            raise serializers.ValidationError(
                'Invalid product.'
            )

        return value


# =========================================================
# CREATE ORDER SERIALIZER
# =========================================================

class CreateOrderSerializer(
    serializers.Serializer
):

    # =====================================================
    # CUSTOMER
    # =====================================================

    user = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all()
    )

    # =====================================================
    # STORE
    # =====================================================

    store_id = serializers.IntegerField()

    # =====================================================
    # PAYMENT
    # =====================================================

    payment_method = serializers.ChoiceField(

        choices=[

            'wallet',

            'bank',

        ]

    )

    # =====================================================
    # SHIPPING
    # =====================================================

    shipping_address = serializers.CharField()

    shipping_city = serializers.CharField(
        required=False,
        allow_blank=True
    )

    shipping_state = serializers.CharField(
        required=False,
        allow_blank=True
    )

    shipping_country = serializers.CharField(
        required=False,
        allow_blank=True
    )

    shipping_postal_code = serializers.CharField(
        required=False,
        allow_blank=True
    )

    # =====================================================
    # ITEMS
    # =====================================================

    items = CreateOrderItemSerializer(
        many=True
    )

    # =====================================================
    # VALIDATE STORE
    # =====================================================

    def validate_store_id(
        self,
        value
    ):

        exists = Store.objects.filter(

            id=value,

            is_active=True

        ).exists()

        if not exists:

            raise serializers.ValidationError(
                'Invalid store.'
            )

        return value

    # =====================================================
    # VALIDATE ITEMS
    # =====================================================

    def validate_items(
        self,
        value
    ):

        if not value:

            raise serializers.ValidationError(
                'Order items required.'
            )

        return value

    # =====================================================
    # VALIDATE CUSTOMER
    # =====================================================

    def validate_user(
        self,
        value
    ):

        if not value.is_active:

            raise serializers.ValidationError(
                'Invalid customer.'
            )

        return value


# =========================================================
# VERIFY PIN SERIALIZER
# =========================================================

class VerifyOrderPINSerializer(
    serializers.Serializer
):

    order_id = serializers.UUIDField()

    pin = serializers.CharField(

        min_length=4,

        max_length=10

    )


# =========================================================
# PAY ORDER SERIALIZER
# =========================================================

class PayOrderSerializer(
    serializers.Serializer
):

    order_id = serializers.UUIDField()


# =========================================================
# ORDER ITEM SERIALIZER
# =========================================================

class OrderItemSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = OrderItem

        fields = [

            'id',

            'product_name',

            'product_image',

            'product_description',

            'product_category',

            'size',

            'color',

            'quantity',

            'unit_price',

            'purchase_price',

            'profit_per_unit',

            'total_price',

            'total_purchase_amount',

            'total_profit',

        ]


# =========================================================
# ORDER PAYMENT SERIALIZER
# =========================================================

class OrderPaymentSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = OrderPayment

        fields = [

            'id',

            'payment_method',

            'status',

            'amount',

            'reference',

            'paid_at',

        ]


# =========================================================
# ORDER TIMELINE SERIALIZER
# =========================================================

class OrderTimelineSerializer(
    serializers.ModelSerializer
):

    created_by = serializers.SerializerMethodField()

    class Meta:

        model = OrderTimeline

        fields = [

            'id',

            'status',

            'note',

            'created_by',

            'created_at',

        ]

    def get_created_by(
        self,
        obj
    ):

        if not obj.created_by:

            return None

        return str(
            obj.created_by
        )


# =========================================================
# ORDER LIST SERIALIZER
# =========================================================

class OrderListSerializer(
    serializers.ModelSerializer
):

    total_items = serializers.SerializerMethodField()

    assigned_staff = serializers.SerializerMethodField()

    created_by = serializers.SerializerMethodField()

    class Meta:

        model = Order

        fields = [

            'id',

            'order_number',

            'status',

            'payment_status',

            'payment_method',

            'order_source',

            'buyer_paid',

            'profit',

            'total_charge',

            'total_items',

            'is_paid',

            'is_purchased',

            'is_completed',

            'assigned_staff',

            'created_by',

            'is_customer_notified',

            'created_at',

        ]

    def get_total_items(
        self,
        obj
    ):

        return obj.items.count()

    def get_assigned_staff(
        self,
        obj
    ):

        if not obj.assigned_staff:

            return None

        return {

            'id': obj.assigned_staff.id,

            'email': obj.assigned_staff.email,

        }

    def get_created_by(
        self,
        obj
    ):

        if not obj.created_by:

            return None

        return {

            'id': obj.created_by.id,

            'email': obj.created_by.email,

        }


# =========================================================
# ORDER DETAILS SERIALIZER
# =========================================================

class OrderDetailsSerializer(
    serializers.ModelSerializer
):

    items = OrderItemSerializer(
        many=True,
        read_only=True
    )

    payment = OrderPaymentSerializer(
        read_only=True
    )

    timeline = OrderTimelineSerializer(
        many=True,
        read_only=True
    )

    total_items = serializers.SerializerMethodField()

    assigned_staff = serializers.SerializerMethodField()

    created_by = serializers.SerializerMethodField()

    class Meta:

        model = Order

        fields = [

            'id',

            'order_number',

            'status',

            'payment_status',

            'payment_method',

            'order_source',

            'customer_name',

            'customer_email',

            'customer_phone',

            'assigned_staff',

            'created_by',

            'is_customer_notified',

            'customer_notified_at',

            'shipping_address',

            'shipping_city',

            'shipping_state',

            'shipping_country',

            'shipping_postal_code',

            'buyer_paid',

            'purchase_amount',

            'profit',

            'subtotal',

            'tax',

            'shipping_fee',

            'total_charge',

            'total_items',

            'is_paid',

            'is_processed',

            'is_purchased',

            'is_completed',

            'is_cancelled',

            'admin_note',

            'created_at',

            'purchased_at',

            'completed_at',

            'items',

            'payment',

            'timeline',

        ]

    def get_total_items(
        self,
        obj
    ):

        return obj.items.count()

    def get_assigned_staff(
        self,
        obj
    ):

        if not obj.assigned_staff:

            return None

        return {

            'id': obj.assigned_staff.id,

            'email': obj.assigned_staff.email,

        }

    def get_created_by(
        self,
        obj
    ):

        if not obj.created_by:

            return None

        return {

            'id': obj.created_by.id,

            'email': obj.created_by.email,

        }