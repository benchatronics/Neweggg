# =========================================================
# PRODUCT DETAILS VIEW
# newegg_app/staff_cart_view.py
# =========================================================

from django.shortcuts import (
    render,
    get_object_or_404,
)



# =========================================================
# PRODUCT DETAILS
# =========================================================

def product_details_view(request):

    return render(request, 'staff/staff_cart_product_details.html')



def cart_details_view(request):

    return render(request, 'staff/cart_details.html')

def pay_now_view(request):

    return render(request, 'staff/staff_pay.html')

