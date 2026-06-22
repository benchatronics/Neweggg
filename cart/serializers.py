# =========================================================
# CART SERIALIZERS
# cart/serializers.py
# =========================================================

from django.contrib.auth import get_user_model

from rest_framework import serializers

from cart.models import (

    Cart,

    CartItem,

    SavedItem,

)

from newegg_app.warehouse_store_model import (
    StoreProduct,
)


User = get_user_model()


# =========================================================
# ADD TO CART
# =========================================================

class AddToCartSerializer(
    serializers.Serializer
):

    # =====================================================
    # OPTIONAL CUSTOMER
    # =====================================================

    user_id = serializers.UUIDField(
        required=False
    )

    # =====================================================
    # PRODUCT
    # =====================================================

    #store_product_id = serializers.UUIDField()
    store_product_id = serializers.IntegerField()

    quantity = serializers.IntegerField(
        min_value=1,
        default=1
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

        ).exists()

        if not exists:

            raise serializers.ValidationError(
                'Invalid product.'
            )

        return value

    # =====================================================
    # VALIDATE CUSTOMER
    # =====================================================

    def validate_user_id(
        self,
        value
    ):

        exists = User.objects.filter(
            id=value
        ).exists()

        if not exists:

            raise serializers.ValidationError(
                'Invalid customer.'
            )

        return value


# =========================================================
# UPDATE CART ITEM
# =========================================================

class UpdateCartItemSerializer(
    serializers.Serializer
):

    cart_item_id = serializers.UUIDField()

    quantity = serializers.IntegerField(
        min_value=1
    )


# =========================================================
# REMOVE CART ITEM
# =========================================================

class RemoveCartItemSerializer(
    serializers.Serializer
):

    cart_item_id = serializers.UUIDField()


# =========================================================
# MOVE TO WISHLIST
# =========================================================

class MoveToWishlistSerializer(
    serializers.Serializer
):

    cart_item_id = serializers.UUIDField()


# =========================================================
# MOVE WISHLIST TO CART
# =========================================================

class MoveWishlistToCartSerializer(
    serializers.Serializer
):

    saved_item_id = serializers.UUIDField()


# =========================================================
# CART ITEM SERIALIZER
# =========================================================

class CartItemSerializer(
    serializers.ModelSerializer
):

    product_name = serializers.CharField(
        source='store_product.name',
        read_only=True
    )

    product_image = serializers.ImageField(
        source='store_product.image',
        read_only=True
    )

    product_stock = serializers.IntegerField(
        source='store_product.stock',
        read_only=True
    )

    product_slug = serializers.CharField(
        source='store_product.slug',
        read_only=True
    )

    product_price = serializers.DecimalField(
        source='store_product.price',
        max_digits=14,
        decimal_places=2,
        read_only=True
    )

    class Meta:

        model = CartItem

        fields = [

            'id',

            'product_name',

            'product_image',

            'product_stock',

            'product_slug',

            'product_price',

            'quantity',

            'size',

            'color',

            'staff_cost',
            'profit',
            'customer_price',

            'total_price',

            'added_at',

        ]


# =========================================================
# CART SERIALIZER
# =========================================================

class CartSerializer(
    serializers.ModelSerializer
):

    items = CartItemSerializer(
        many=True,
        read_only=True
    )

    store_name = serializers.CharField(
        source='store.name',
        read_only=True
    )

    assigned_staff = serializers.SerializerMethodField()

    created_by = serializers.SerializerMethodField()

    customer = serializers.SerializerMethodField()

    class Meta:

        model = Cart

        fields = [

            'id',

            'customer',

            'store_name',

            'status',

            'cart_source',

            'total_staff_cost',
            'total_profit',
            'customer_total',

            'total_quantity',

            'total_items',

            'is_active',

            'is_customer_notified',

            'customer_notified_at',

            'assigned_staff',

            'created_by',

            'items',

            'created_at',

            'updated_at',

        ]

    # =====================================================
    # CUSTOMER
    # =====================================================

    def get_customer(
        self,
        obj
    ):

        return {

            'id': obj.user.id,

            'email': obj.user.email,

            'username': obj.user.username,

        }

    # =====================================================
    # ASSIGNED STAFF
    # =====================================================

    def get_assigned_staff(
        self,
        obj
    ):

        if not obj.assigned_staff:

            return None

        return {

            'id': obj.assigned_staff.id,

            'email': obj.assigned_staff.email,

            'username': (
                obj.assigned_staff.username
            ),

        }

    # =====================================================
    # CREATED BY
    # =====================================================

    def get_created_by(
        self,
        obj
    ):

        if not obj.created_by:

            return None

        return {

            'id': obj.created_by.id,

            'email': obj.created_by.email,

            'username': (
                obj.created_by.username
            ),

        }


# =========================================================
# SAVED ITEM SERIALIZER
# =========================================================

class SavedItemSerializer(
    serializers.ModelSerializer
):

    product_name = serializers.CharField(
        source='store_product.name',
        read_only=True
    )

    product_image = serializers.ImageField(
        source='store_product.image',
        read_only=True
    )

    product_price = serializers.DecimalField(
        source='store_product.price',
        max_digits=14,
        decimal_places=2,
        read_only=True
    )

    product_slug = serializers.CharField(
        source='store_product.slug',
        read_only=True
    )

    class Meta:

        model = SavedItem

        fields = [

            'id',

            'product_name',

            'product_image',

            'product_price',

            'product_slug',

            'created_at',

        ]