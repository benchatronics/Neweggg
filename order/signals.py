# =========================================================
# SIGNALS
# orders/signals.py
# =========================================================

from django.db.models.signals import (
    post_save
)

from django.dispatch import receiver

from order.models import (
    OrderItem
)


# =========================================================
# AUTO UPDATE ORDER TOTALS
# =========================================================

@receiver(
    post_save,
    sender=OrderItem
)
def update_order_totals(
    sender,
    instance,
    created,
    **kwargs
):

    instance.order.calculate_totals()