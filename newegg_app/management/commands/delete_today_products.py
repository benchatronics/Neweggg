from datetime import datetime
from django.core.management.base import BaseCommand
from newegg_app.warehouse_store_model import WarehouseProduct

"""
And it should be run like this
python manage.py delete_today_products --date 2026-07-09
"""

class Command(BaseCommand):
    help = "Delete warehouse products for a specific date"

    def add_arguments(self, parser):
        parser.add_argument(
            "--date",
            type=str,
            required=True,
            help="Date in YYYY-MM-DD format",
        )

    def handle(self, *args, **options):
        date_str = options["date"]

        try:
            target_date = datetime.strptime(date_str, "%Y-%m-%d").date()
        except ValueError:
            self.stdout.write(self.style.ERROR("Invalid date format. Use YYYY-MM-DD"))
            return

        products = WarehouseProduct.objects.filter(created_at__date=target_date)

        count = products.count()
        products.delete()

        self.stdout.write(
            self.style.SUCCESS(
                f"Deleted {count} products created on {target_date}."
            )
        )