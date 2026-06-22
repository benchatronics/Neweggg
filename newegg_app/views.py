import json

from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum
from django.db.models.functions import TruncMonth
from django.http import HttpResponse
from django.shortcuts import render

from accounts.models import CustomerProfile

from cart.models import (
    Cart,
    CartItem,
)

from newegg_app.warehouse_store_model import (
    Store,
    StoreProduct,
    WarehouseCategory,
    WarehouseProduct,
)

from newegg_app.warehouse_store_view import (
    get_user_store,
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
def dashboard_view(request):

    store = get_user_store(request.user)

    profile = (
        CustomerProfile.objects
        .filter(user=request.user)
        .select_related("user")
        .first()
    )

    # =====================================================
    # STAFF DASHBOARD
    # =====================================================

    if request.user.is_staff:

        orders = (
            Cart.objects
            .filter(
                assigned_staff_id=request.user.id
            )
            .select_related(
                "user",
                "assigned_staff",
                "store",
            )
        )

        approved_products = (

            StoreProduct.objects

            .filter(
                cart_items__cart__assigned_staff_id=request.user.id,
                is_active=True,
            )

            .distinct()

        )

        trending_products = (

            approved_products

            .order_by(
                "-sales_count"
            )[:5]

        )

        categories = (

            WarehouseCategory.objects

            .filter(
                store_products__cart_items__cart__assigned_staff_id=request.user.id
            )

            .annotate(
                product_count=Count(
                    "store_products",
                    distinct=True,
                )
            )

            .distinct()

            .order_by(
                "-product_count"
            )[:4]

        )

    # =====================================================
    # STORE OWNER DASHBOARD
    # =====================================================

    else:

        products = (

            StoreProduct.objects

            .filter(
                store=store
            )

        )

        approved_products = (

            products.filter(
                status=StoreProduct.STATUS_APPROVED
            )

        )

        orders = (

            Cart.objects

            .filter(
                store=store
            )

            .select_related(
                "user",
                "assigned_staff",
                "store",
            )

        )

        trending_products = (

            approved_products

            .order_by(
                "-sales_count"
            )[:5]

        )

        categories = (

            WarehouseCategory.objects

            .filter(
                store_products__store=store
            )

            .annotate(
                product_count=Count(
                    "store_products",
                    distinct=True,
                )
            )

            .distinct()

            .order_by(
                "-product_count"
            )[:4]

        )

    # =====================================================
    # METRICS
    # =====================================================

    total_sales = (

        orders.aggregate(
            total=Sum("customer_total")
        )["total"]

        or 0

    )

    total_profit = (

        orders.aggregate(
            total=Sum("total_profit")
        )["total"]

        or 0

    )

    total_orders = orders.count()

    completed_orders = (

        orders.filter(
            status="completed"
        ).count()

    )

    pending_orders = (

        orders.exclude(
            status="completed"
        ).count()

    )

    warehouse_count = (

        WarehouseProduct.objects

        .filter(
            is_active=True
        )

        .count()

    )

    my_products_count = approved_products.count()

    # =====================================================
    # RECENT ORDERS
    # =====================================================

    recent_orders = (

        orders

        .order_by(
            "-created_at"
        )[:10]

    )

    # =====================================================
    # CHART DATA
    # =====================================================

    month_names = [

        "Jan",
        "Feb",
        "Mar",
        "Apr",
        "May",
        "Jun",
        "Jul",
        "Aug",
        "Sep",
        "Oct",
        "Nov",
        "Dec",

    ]

    monthly_sales = {
        month: 0
        for month in month_names
    }

    sales_data = (

        orders

        .filter(
            status="completed"
        )

        .annotate(
            month=TruncMonth(
                "created_at"
            )
        )

        .values(
            "month"
        )

        .annotate(
            total=Sum(
                "customer_total"
            )
        )

        .order_by(
            "month"
        )

    )

    for row in sales_data:

        if row["month"]:

            month_name = (

                row["month"]

                .strftime("%b")

            )

            monthly_sales[
                month_name
            ] = float(
                row["total"] or 0
            )

    chart_labels = list(
        monthly_sales.keys()
    )

    chart_sales = list(
        monthly_sales.values()
    )

    chart_visitors = [

        int(value / 10)

        if value else 0

        for value in chart_sales

    ]

    context = {

        "store": store,

        "profile": profile,

        "warehouse_count": warehouse_count,

        "my_products_count": my_products_count,

        "total_sales": total_sales,

        "total_profit": total_profit,

        "total_orders": total_orders,

        "completed_orders": completed_orders,

        "pending_orders": pending_orders,

        "recent_orders": recent_orders,

        "trending_products": trending_products,

        "categories": categories,

        "chart_labels": json.dumps(
            chart_labels
        ),

        "chart_sales": json.dumps(
            chart_sales
        ),

        "chart_visitors": json.dumps(
            chart_visitors
        ),

        "active_tab": "store",

    }

    return render(
        request,
        "newegg/dashboard.html",
        context,
    )


def personal_info(request):
    return render(request, "newegg/profile_settings.html")

def info_view(request):
    return render(request, "newegg/profile_settings.html")

