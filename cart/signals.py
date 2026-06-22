# =========================================================
# CART SIGNALS
# cart/signals.py
# =========================================================

from django.db.models.signals import (
    post_save,
    post_delete,
)

from django.dispatch import receiver

from cart.models import (
    CartItem,
)


# =========================================================
# UPDATE CART TOTALS
# =========================================================

@receiver(
    post_save,
    sender=CartItem
)
def update_cart_totals_on_save(
    sender,
    instance,
    **kwargs
):

    instance.cart.calculate_totals()


# =========================================================
# UPDATE TOTALS ON DELETE
# =========================================================

@receiver(
    post_delete,
    sender=CartItem
)
def update_cart_totals_on_delete(
    sender,
    instance,
    **kwargs
):

    cart = instance.cart

    if cart:

        cart.calculate_totals()