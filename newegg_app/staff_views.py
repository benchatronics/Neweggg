# =========================================================
# STAFF VIEWS
# staff/views.py
# =========================================================

from django.contrib import messages


from django.contrib.auth.decorators import (
    login_required,
)

from django.db.models import Q

from django.shortcuts import (

    get_object_or_404,

    redirect,

    render,

)

from accounts.models import (
    CustomerProfile,
)

from cart.models import (
    Cart,
)

from order.models import (
    Order,
)

from newegg_app.warehouse_store_model import (

    Store,

    WarehouseCategory,

    WarehouseProduct,

    StoreProduct,

)

from staff_dashboard.decorators import staff_required



# =========================================================
# MARKETPLACE VIEW
# =========================================================
@staff_required
@login_required
def marketplace_view(request):

    store = Store.objects.filter(
        owner=request.user
    ).first()

    # =====================================================
    # REQUEST PARAMS
    # =====================================================

    query = request.GET.get(
        "q",
        ""
    ).strip()

    category_id = request.GET.get(
        "category",
        ""
    ).strip()

    price_range = request.GET.get(
        "price",
        ""
    ).strip()

    # =====================================================
    # PRODUCTS
    # =====================================================

    products = (

        StoreProduct.objects.filter(

            is_active=True,

            status__in=[

                StoreProduct.STATUS_APPROVED,

                StoreProduct.STATUS_PAID,

                StoreProduct.STATUS_PROCESSING,

                StoreProduct.STATUS_PURCHASED,

                StoreProduct.STATUS_SHIPPED,

                StoreProduct.STATUS_COMPLETED,

            ]

        )

        .select_related(

            "store",

            "warehouse_product",

            "category",

            "assigned_staff",

        )

        .order_by(

            "-imported_at"

        )

    )

    # =====================================================
    # STAFF FILTER
    # =====================================================

    if (

        request.user.is_staff

        and

        not request.user.is_superuser

    ):

        products = products.filter(
            assigned_staff=request.user
        )

    # =====================================================
    # SEARCH
    # =====================================================

    if query:

        products = products.filter(

            Q(name__icontains=query)

            |

            Q(description__icontains=query)

            |

            Q(category__name__icontains=query)

            |

            Q(store__name__icontains=query)

        )

    # =====================================================
    # CATEGORY
    # =====================================================

    if category_id:

        products = products.filter(
            category_id=category_id
        )

    # =====================================================
    # PRICE FILTER
    # =====================================================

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

    current_cart = Cart.objects.filter(
    assigned_staff=request.user,
    status='active',
    is_active=True,
    ).first()

    # =====================================================
    # CONTEXT
    # =====================================================

    context = {

        "store": store,

        "products": products,

        "categories": (

            WarehouseCategory.objects.filter(
                is_active=True
            )
        ),

        "warehouse_count": (

            WarehouseProduct.objects.filter(
                is_active=True
            ).count()

        ),

        "my_products_count": (

            StoreProduct.objects.filter(

                assigned_staff=request.user,

                is_active=True,

            ).count()

        ),

        "active_tab": "marketplace",
        "current_cart": current_cart,

    }

    return render(

        request,

        "staff/marketplace.html",

        context,

    )


# =========================================================
# STAFF DASHBOARD
# =========================================================
@staff_required
@login_required
def staff_dashboard_view(request):

    if not request.user.is_staff:

        messages.error(
            request,
            "Access denied."
        )

        return redirect("home")

    # =====================================================
    # CUSTOMERS
    # =====================================================

    customers = (

        CustomerProfile.objects.filter(

            assigned_staff=request.user

        )

        .select_related(
            "user"
        )

        .order_by(
            "-created_at"
        )

    )

    # =====================================================
    # PRODUCTS
    # =====================================================

    imported_products = (

        StoreProduct.objects.filter(
            assigned_staff=request.user
        )

    )

    # =====================================================
    # CARTS
    # =====================================================

    carts = Cart.objects.filter(
        assigned_staff=request.user
    )

    # =====================================================
    # ORDERS
    # =====================================================

    orders = Order.objects.filter(
        assigned_staff=request.user
    )

    # =====================================================
    # COUNTS
    # =====================================================

    pending_review_count = imported_products.filter(

        status=StoreProduct.STATUS_PENDING_REVIEW

    ).count()

    awaiting_payment_count = imported_products.filter(

        status=StoreProduct.STATUS_AWAITING_PAYMENT

    ).count()

    paid_count = imported_products.filter(

        status=StoreProduct.STATUS_PAID

    ).count()

    pending_orders_count = orders.filter(
        status="pending"
    ).count()

    paid_orders_count = orders.filter(
        payment_status="paid"
    ).count()

    completed_orders_count = orders.filter(
        status="completed"
    ).count()

    # =====================================================
    # CONTEXT
    # =====================================================

    context = {

        "customers": customers[:10],

        "customer_count": customers.count(),

        "imported_products_count": (
            imported_products.count()
        ),

        "cart_count": carts.count(),

        "order_count": orders.count(),

        "pending_orders_count": (
            pending_orders_count
        ),

        "paid_orders_count": (
            paid_orders_count
        ),

        "completed_orders_count": (
            completed_orders_count
        ),

        "pending_review_count": (
            pending_review_count
        ),

        "awaiting_payment_count": (
            awaiting_payment_count
        ),

        "paid_count": paid_count,

        "recent_orders": (

            orders.order_by(
                "-created_at"
            )[:10]

        ),

        "recent_carts": (

            carts.order_by(
                "-updated_at"
            )[:10]

        ),

    }

    return render(

        request,

        "staff/dashboard.html",

        context,

    )


# =========================================================
# STAFF CUSTOMERS
# =========================================================
@staff_required
@login_required
def staff_customers_view(request):

    if not request.user.is_staff:

        messages.error(
            request,
            "Access denied."
        )

        return redirect("home")

    customers = (

        CustomerProfile.objects.filter(

            assigned_staff=request.user

        )

        .select_related(
            "user"
        )

        .order_by(
            "-created_at"
        )

    )

    context = {

        "customers": customers,

    }

    return render(

        request,

        "staff/customers.html",

        context,

    )


# =========================================================
# CUSTOMER DETAILS
# =========================================================

@login_required
def customer_detail_view(

    request,

    customer_id

):

    if not request.user.is_staff:

        messages.error(
            request,
            "Access denied."
        )

        return redirect("home")

    customer = get_object_or_404(

        CustomerProfile.objects.select_related(
            "user"
        ),

        id=customer_id,

        assigned_staff=request.user,

    )

    carts = Cart.objects.filter(
        user=customer.user
    )

    orders = Order.objects.filter(
        user=customer.user
    )

    imported_products = (

        StoreProduct.objects.filter(
            assigned_staff=request.user,
            store__owner=customer.user,
        )

    )

    context = {

        "customer": customer,

        "carts": carts,

        "orders": orders,

        "imported_products": (
            imported_products
        ),

    }

    return render(

        request,

        "staff/customer_detail.html",

        context,

    )


# =========================================================
# STAFF IMPORTS
# =========================================================
@staff_required
@login_required
def staff_imports_view(request):

    if not request.user.is_staff:

        messages.error(
            request,
            "Access denied."
        )

        return redirect("home")

    status_filter = request.GET.get(
        "status"
    )

    query = (

        StoreProduct.objects.filter(
            assigned_staff=request.user
        )

        .select_related(

            "store",

            "warehouse_product",

            "assigned_staff",

        )

        .order_by(

            "-imported_at"

        )

    )

    if status_filter:

        query = query.filter(
            status=status_filter
        )

    context = {

        "products": query,

        "pending_review_count": (
            query.filter(
                status=StoreProduct.STATUS_PENDING_REVIEW
            ).count()
        ),

        "approved_count": (
            query.filter(
                status=StoreProduct.STATUS_APPROVED
            ).count()
        ),

        "awaiting_payment_count": (
            query.filter(
                status=StoreProduct.STATUS_AWAITING_PAYMENT
            ).count()
        ),

        "paid_count": (
            query.filter(
                status=StoreProduct.STATUS_PAID
            ).count()
        ),

    }

    return render(

        request,

        "staff/imports.html",

        context,

    )


# =========================================================
# STAFF IMPORT DETAIL
# =========================================================
@staff_required
@login_required
def staff_import_detail_view(

    request,

    product_id

):

    if not request.user.is_staff:

        messages.error(
            request,
            "Access denied."
        )

        return redirect("home")

    product = get_object_or_404(

        StoreProduct.objects.select_related(

            "store",

            "warehouse_product",

            "assigned_staff",

        ),

        id=product_id,

        assigned_staff=request.user,

    )

    context = {

        "product": product,

    }

    return render(

        request,

        "staff/import_detail.html",

        context,

    )


# =========================================================
# APPROVE IMPORT
# =========================================================

@login_required
def approve_import_view(

    request,

    product_id

):

    if not request.user.is_staff:

        messages.error(
            request,
            "Access denied."
        )

        return redirect("home")

    product = get_object_or_404(

        StoreProduct,

        id=product_id,

        assigned_staff=request.user,

    )

    product.status = (
        StoreProduct.STATUS_APPROVED
    )

    product.save(

        update_fields=[

            "status",

            "updated_at",

        ]

    )

    messages.success(

        request,

        "Product import approved."

    )

    return redirect(

        "staff:staff-import-detail",

        product.id,

    )


# =========================================================
# REJECT IMPORT
# =========================================================

@login_required
def reject_import_view(

    request,

    product_id

):

    if not request.user.is_staff:

        messages.error(
            request,
            "Access denied."
        )

        return redirect("home")

    product = get_object_or_404(

        StoreProduct,

        id=product_id,

        assigned_staff=request.user,

    )

    rejection_reason = request.POST.get(
        "rejection_reason",
        ""
    )

    product.status = (
        StoreProduct.STATUS_REJECTED
    )

    product.rejection_reason = (
        rejection_reason
    )

    product.save(

        update_fields=[

            "status",

            "rejection_reason",

            "updated_at",

        ]

    )

    messages.success(

        request,

        "Imported product rejected."

    )

    return redirect(

        "staff:staff-import-detail",

        product.id,

    )


# =========================================================
# APPROVED IMPORTS
# =========================================================

@login_required
def approved_imports_view(request):

    if not request.user.is_staff:

        messages.error(
            request,
            "Access denied."
        )

        return redirect("home")

    products = (

        StoreProduct.objects.filter(

            assigned_staff=request.user,

            status=StoreProduct.STATUS_APPROVED,

        )

        .select_related(

            "store",

            "warehouse_product",

        )

        .order_by(

            "-updated_at"

        )

    )

    context = {

        "products": products,

    }

    return render(

        request,

        "staff/approved_imports.html",

        context,

    )


# =========================================================
# PENDING PAYMENT IMPORTS
# =========================================================

@login_required
def pending_payment_imports_view(
    request
):

    if not request.user.is_staff:

        messages.error(
            request,
            "Access denied."
        )

        return redirect("home")

    products = (

        StoreProduct.objects.filter(

            assigned_staff=request.user,

            status=StoreProduct.STATUS_AWAITING_PAYMENT,

        )

        .select_related(

            "store",

            "warehouse_product",

        )

        .order_by(

            "-updated_at"

        )

    )

    context = {

        "products": products,

    }

    return render(

        request,

        "staff/pending_payment_imports.html",

        context,

    )


@staff_required
@login_required
def staff_carts_view(request):

    if not request.user.is_staff:

        return redirect('newegg_app:dashboard')

    carts = (

        Cart.objects

        .select_related(
            'user',
            'store',
        )

        .prefetch_related(
            'items',
        )

        .filter(
            assigned_staff=request.user,
            is_active=True,
        )

        .order_by(
            '-updated_at'
        )

    )

    context = {
        "active_tab": "staff_carts",


        'carts': carts,

    }

    return render(

        request,

        'staff/cart_list.html',

        context,

    )