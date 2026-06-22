from cart.models import Cart

def order_counts(request):
    if request.user.is_authenticated:
        pending_count = Cart.objects.filter(
            user=request.user,
            status="customer_notified"
        ).count()
    else:
        pending_count = 0

    return {
        "pending_count": pending_count
    }