from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand

from newegg_app.warehouse_store_model import WarehouseProduct


class Command(BaseCommand):
    help = "Export all warehouse products"

    def handle(self, *args, **kwargs):

        products = WarehouseProduct.objects.select_related(
            "category"
        ).order_by(
            "category__name",
            "name",
        )

        output_file = (
            Path(settings.BASE_DIR)
            / "warehouse_products.txt"
        )

        with open(output_file, "w", encoding="utf-8") as f:

            f.write(f"Total Products: {products.count()}\n")
            f.write("=" * 70 + "\n\n")

            current_category = None

            for i, product in enumerate(products, start=1):

                if product.category != current_category:
                    current_category = product.category

                    f.write(
                        f"\n\n===== {current_category.name.upper()} =====\n\n"
                    )

                f.write(
                    f"{i}. {product.name}\n"
                )

        self.stdout.write(
            self.style.SUCCESS(
                f"Exported {products.count()} products to:\n{output_file}"
            )
        )