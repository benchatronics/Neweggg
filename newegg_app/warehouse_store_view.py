from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render


from django.shortcuts import (
    render,
    get_object_or_404,
)

from django.contrib.auth.decorators import login_required

from cart.models import (
    CartItem,
)

from .warehouse_store_model import (
    WarehouseProduct,
    StoreProduct,
)

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import (
    get_object_or_404,
    redirect,
)

from cart.models import CartItem

from .warehouse_store_model import (
    StoreProduct,
)


from .warehouse_store_model import (
    Store,
    WarehouseCategory,
    WarehouseProduct,
    StoreProduct,
)


def get_user_store(user):
    store, created = Store.objects.get_or_create(
        owner=user,
        defaults={
            "name": f"{user.first_name or user.username} Store",
            "credit_score": 300,
            "followers": 50,
            "rating": 4.7,
            "rating_count": 0,
            "is_verified": True,
        },
    )
    return store


@login_required
def warehouse_view(request):

    store = get_user_store(request.user)

    query = request.GET.get("q", "").strip()
    category_id = request.GET.get("category", "").strip()
    price_range = request.GET.get("price", "").strip()

    products = (
        WarehouseProduct.objects
        .filter(is_active=True)
        .select_related("category")
        .order_by("-created_at")
    )

    if query:
        products = products.filter(
            Q(name__icontains=query)
            | Q(description__icontains=query)
            | Q(category__name__icontains=query)
        )

    if category_id:
        products = products.filter(
            category_id=category_id
        )

    if price_range == "0-500":
        products = products.filter(
            price__gte=0,
            price__lte=500
        )

    elif price_range == "500-1000":
        products = products.filter(
            price__gte=500,
            price__lte=1000
        )

    elif price_range == "1000+":
        products = products.filter(
            price__gte=1000
        )

    imported_ids = list(
        StoreProduct.objects.filter(
            store=store
        ).values_list(
            "warehouse_product_id",
            flat=True
        )
    )

    context = {
        "store": store,

        "products": products,

        "categories": WarehouseCategory.objects.filter(
            is_active=True
        ),

        "imported_ids": imported_ids,

        "warehouse_count": WarehouseProduct.objects.filter(
            is_active=True
        ).count(),

        "my_products_count": StoreProduct.objects.filter(
            store=store,
            is_active=True,
            status=StoreProduct.STATUS_APPROVED,
        ).count(),

        "active_tab": "warehouse",
    }

    return render(
        request,
        "newegg/warehouse.html",
        context
    )

@login_required
def my_products_view(request):

    store = get_user_store(request.user)

    query = request.GET.get("q", "").strip()
    category_id = request.GET.get("category", "").strip()
    price_range = request.GET.get("price", "").strip()

    products = (
        StoreProduct.objects
        .filter(
            store=store,
            is_active=True,
            status=StoreProduct.STATUS_APPROVED,
        )
        .select_related("warehouse_product", "category")
        .order_by("-imported_at")
    )

    if query:
        products = products.filter(
            Q(name__icontains=query)
            | Q(description__icontains=query)
            | Q(category__name__icontains=query)
            | Q(warehouse_product__name__icontains=query)
            | Q(warehouse_product__description__icontains=query)
        )

    if category_id:
        products = products.filter(category_id=category_id)

    if price_range == "0-500":
        products = products.filter(
            price__gte=0,
            price__lte=500
        )

    elif price_range == "500-1000":
        products = products.filter(
            price__gte=500,
            price__lte=1000
        )

    elif price_range == "1000+":
        products = products.filter(
            price__gte=1000
        )

    context = {
        "store": store,

        "products": products,

        "categories": WarehouseCategory.objects.filter(
            is_active=True
        ),

        "warehouse_count": WarehouseProduct.objects.filter(
            is_active=True
        ).count(),

        "my_products_count": StoreProduct.objects.filter(
            store=store,
            is_active=True,
            status=StoreProduct.STATUS_APPROVED,
        ).count(),

        "active_tab": "my_products",
    }

    return render(
        request,
        "newegg/my_products.html",
        context
    )

@login_required
def import_product_view(
    request,
    product_id
):

    store = get_user_store(
        request.user
    )

    if not store.is_active:

        messages.error(

            request,

            (
                "Your store is currently "
                "inactive. Please contact support."
            )

        )

        return redirect(
            "newegg_app:warehouse"
        )

    warehouse_product = get_object_or_404(

        WarehouseProduct,

        id=product_id,

        is_active=True,

    )

    if request.method != "POST":

        return redirect(
            "newegg_app:warehouse"
        )

    # =================================
    # ASSIGNED STAFF
    # =================================
    assigned_staff = request.user.customer_profile.assigned_staff

    if not warehouse_product.in_stock:

        messages.error(

            request,

            (
                "This product is currently "
                "out of stock."
            )

        )

        return redirect(
            "newegg_app:warehouse"
        )



    store_product, created = (

        StoreProduct.objects.get_or_create(

            store=store,

            warehouse_product=warehouse_product,

            defaults={

                # =================================
                # PRODUCT SNAPSHOT
                # =================================

                "name":
                    warehouse_product.name,

                "assigned_staff":
                    assigned_staff,

                "description":
                    warehouse_product.description,

                "image":
                    warehouse_product.image,

                "category":
                    warehouse_product.category,

                # =================================
                # PRICING SNAPSHOT
                # =================================

                "price":
                    warehouse_product.price,

                "estimated_profit":
                    warehouse_product.estimated_profit,

                "old_price":
                    warehouse_product.old_price,

                # =================================
                # PRODUCT STATS SNAPSHOT
                # =================================

                "rating":
                    warehouse_product.rating,

                "rating_count":
                    warehouse_product.rating_count,

                "stock":
                    warehouse_product.warehouse_stock,

                # =================================
                # STATUS
                # =================================

                "status":
                    StoreProduct.STATUS_APPROVED,

                "is_active":
                    True,

            },

        )

    )

    if created:

        warehouse_product.import_count += 1

        warehouse_product.save(

            update_fields=[
                "import_count"
            ]

        )

        messages.success(

            request,

            (
                "Product imported "
                "successfully."
            )

        )

    else:

        messages.info(

            request,

            (
                "This product is already "
                "in your store."
            )

        )

    return redirect(
        "newegg_app:warehouse"
    )



@login_required
def unimport_product_view(
    request,
    product_id
):

    store = get_user_store(
        request.user
    )

    if request.method != "POST":

        return redirect(
            "newegg_app:warehouse"
        )

    store_product = get_object_or_404(

        StoreProduct,

        store=store,

        warehouse_product_id=product_id,

    )

    # =====================================
    # STAFF ALREADY ASSIGNED
    # =====================================

    if store_product.assigned_staff:

        messages.error(

            request,

            (
                "This product cannot be removed "
                "because it has already been "
                "assigned to a staff member."
            )

        )

        return redirect(
            "newegg_app:warehouse"
        )

    # =====================================
    # PRODUCT EXISTS IN CART
    # =====================================

    if CartItem.objects.filter(
        store_product=store_product
    ).exists():

        messages.error(

            request,

            (
                "This product cannot be removed "
                "because it has already been "
                "added to your cart."
            )

        )

        return redirect(
            "newegg_app:warehouse"
        )

    # =====================================
    # PRODUCT STATUS CHECK
    # =====================================

    blocked_statuses = [

        StoreProduct.STATUS_ORDER_CREATED,

        StoreProduct.STATUS_AWAITING_PAYMENT,

        StoreProduct.STATUS_PAID,

        StoreProduct.STATUS_PROCESSING,

        StoreProduct.STATUS_PURCHASED,

        StoreProduct.STATUS_SHIPPED,

        StoreProduct.STATUS_COMPLETED,

    ]

    if store_product.status in blocked_statuses:

        messages.error(

            request,

            (
                "This product cannot be removed "
                "because it is already in the "
                "order workflow."
            )

        )

        return redirect(
            "newegg_app:warehouse"
        )

    warehouse_product = (
        store_product.warehouse_product
    )

    store_product.delete()

    if warehouse_product.import_count > 0:

        warehouse_product.import_count -= 1

        warehouse_product.save(
            update_fields=[
                "import_count"
            ]
        )

    messages.success(

        request,

        (
            "Product removed from your store "
            "successfully."
        )

    )

    return redirect(
        "newegg_app:warehouse"
    )



@login_required
def warehouse_product_detail(
    request,
    product_id,
):
    product = get_object_or_404(

        WarehouseProduct.objects.select_related(
            "category"
        ),

        id=product_id,

        is_active=True,
    )

    store = get_user_store(
        request.user
    )

    imported_product = StoreProduct.objects.filter(

        store=store,

        warehouse_product=product,

    ).first()

    can_unimport = False

    if imported_product:

        has_cart_usage = CartItem.objects.filter(
            store_product=imported_product
        ).exists()

        locked_statuses = [

            StoreProduct.STATUS_ORDER_CREATED,

            StoreProduct.STATUS_AWAITING_PAYMENT,

            StoreProduct.STATUS_PAID,

            StoreProduct.STATUS_PROCESSING,

            StoreProduct.STATUS_PURCHASED,

            StoreProduct.STATUS_SHIPPED,

            StoreProduct.STATUS_COMPLETED,

        ]

        can_unimport = (

            not has_cart_usage

            and

            not imported_product.is_paid

            and

            imported_product.status
            not in locked_statuses
        )

    context = {

        "product": product,

        "imported_product": imported_product,

        "is_imported": imported_product is not None,

        "can_unimport": can_unimport,

    }

    return render(

        request,

        "newegg/product_detail.html",

        context,
    )