import uuid


def generate_order_number():

    return (

        f"ORD-"

        f"{uuid.uuid4().hex[:10].upper()}"

    )