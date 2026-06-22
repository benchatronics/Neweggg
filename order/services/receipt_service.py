# =========================================================
# ORDER RECEIPT SERVICE
# services/receipt_service.py
# =========================================================

import uuid

from order.models import (
    OrderReceipt
)


# =========================================================
# GENERATE RECEIPT
# =========================================================

def generate_order_receipt(
    *,
    order
):

    exists = hasattr(
        order,
        'receipt'
    )

    if exists:

        return order.receipt

    receipt = OrderReceipt.objects.create(

        order=order,

        receipt_number=(
            f"RCPT-"
            f"{uuid.uuid4().hex[:10].upper()}"
        )

    )

    return receipt