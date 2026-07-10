from django.core.management.base import BaseCommand
from django.utils import timezone

from newegg_app.warehouse_store_model import WarehouseProduct


class Command(BaseCommand):
    help = "Delete all warehouse products created today"

    def handle(self, *args, **kwargs):
        today = timezone.localdate()

        products = WarehouseProduct.objects.filter(
            created_at__date=today
        )

        count = products.count()
        products.delete()

        self.stdout.write(
            self.style.SUCCESS(
                f"Deleted {count} products created today."
            )
        )