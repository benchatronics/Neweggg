
from parler.admin import TranslatableAdmin
from .forms import WarehouseProductAdminForm, WarehouseCategoryAdminForm
from django.contrib import admin, messages
from django.core.exceptions import ValidationError



from .warehouse_store_model import (
    Store,
    WarehouseCategory,
    WarehouseProduct,
    StoreProduct,
)



@admin.register(WarehouseCategory)
class WarehouseCategoryAdmin(TranslatableAdmin):

    form = WarehouseCategoryAdminForm

    readonly_fields = (
        "slug",
    )

    list_display = (
        "name",
        "slug",
        "is_active",
    )

    list_filter = (
        "is_active",
    )

    search_fields = (
        "translations__name",
    )

    ordering = (
        "translations__name",
    )


@admin.register(Store)
class StoreAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "owner",
        "rating",
        "rating_count",
        "credit_score",
        "followers",
        "is_verified",
        "is_active",
        "created_at",
    )

    list_filter = (
        "is_verified",
        "is_active",
        "created_at",
    )

    search_fields = (
        "name",
        "owner__username",
        "owner__email",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    ordering = (
        "-created_at",
    )

    fieldsets = (
        (
            "Store Information",
            {
                "fields": (
                    "owner",
                    "name",
                    "logo",
                )
            },
        ),
        (
            "Store Reputation",
            {
                "fields": (
                    "rating",
                    "rating_count",
                    "credit_score",
                    "followers",
                    "is_verified",
                )
            },
        ),
        (
            "Admin Controls",
            {
                "fields": (
                    "is_active",
                    "admin_note",
                )
            },
        ),
        (
            "Dates",
            {
                "fields": (
                    "created_at",
                    "updated_at",
                )
            },
        ),
    )


@admin.register(WarehouseProduct)
class WarehouseProductAdmin(TranslatableAdmin):

    form = WarehouseProductAdminForm

    list_display = (
        "name",
        "category",
        "price",
        "estimated_profit",
        "warehouse_stock",
        "import_count",
        "is_active",
        "created_at",
    )

    list_filter = (
        "is_active",
        "category",
        "created_at",
    )

    search_fields = (
        "translations__name",
        "category__translations__name",
    )

    readonly_fields = (
        "slug",
        "import_count",
        "created_at",
        "updated_at",
    )

    ordering = (
        "-created_at",
    )

    fieldsets = (
        (
            "Basic Information",
            {
                "fields": (
                    "name",
                    "slug",
                    "category",
                    "description",
                    "image",
                    "image_url",
                )
            },
        ),
        (
            "Pricing & Rating",
            {
                "fields": (
                    "price",
                    "estimated_profit",
                    "old_price",
                    "rating",
                    "rating_count",
                )
            },
        ),
        (
            "Stock",
            {
                "fields": (
                    "warehouse_stock",
                    "import_count",
                )
            },
        ),
        (
            "Admin Controls",
            {
                "fields": (
                    "is_active",
                    "admin_note",
                    "created_by",
                )
            },
        ),
        (
            "Dates",
            {
                "fields": (
                    "created_at",
                    "updated_at",
                )
            },
        ),
    )




@admin.register(StoreProduct)
class StoreProductAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "store",
        "warehouse_product",
        "price",
        "stock",
        "sales_count",
        "status",
        "is_active",
        "is_admin_locked",
        "imported_at",
    )

    list_filter = (
        "status",
        "is_active",
        "is_admin_locked",
        "category",
        "imported_at",
    )

    search_fields = (
        "name",
        "store__name",
        "store__owner__email",
        "warehouse_product__name",
    )

    readonly_fields = (
        "customer_price",
        "imported_at",
        "updated_at",
    )

    ordering = (
        "-imported_at",
    )

    fieldsets = (
        (
            "Store Product",
            {
                "fields": (
                    "store",
                    "warehouse_product",
                )
            },
        ),
        (
            "Product Information",
            {
                "fields": (
                    "name",
                    "description",
                    "image",
                    "category",
                    "image_url",
                )
            },
        ),
        (
            "Pricing & Rating",
            {
                "fields": (
                    "price",
                    "estimated_profit",
                    "customer_price",
                    "old_price",
                    "rating",
                    "rating_count",
                )
            },
        ),
        (
            "Inventory",
            {
                "fields": (
                    "stock",
                    "sales_count",
                )
            },
        ),
        (
            "Admin Controls",
            {
                "fields": (
                    "status",
                    "is_active",
                    "is_admin_locked",
                    "admin_note",
                )
            },
        ),
        (
            "Dates",
            {
                "fields": (
                    "imported_at",
                    "updated_at",
                )
            },
        ),
    )