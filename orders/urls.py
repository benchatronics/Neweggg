from django.urls import path

from . import views

app_name = "orders"

urlpatterns = [

    path(
        "order-list/",
        views.order_list_view,
        name="list",
    ),

    path(
        "<uuid:cart_id>/",
        views.order_detail_view,
        name="detail",
    ),

    path(
        "<uuid:cart_id>/pay/",
        views.order_payment_view,
        name="payment",
    ),

    path(
        "<uuid:cart_id>/success/",
        views.order_success_view,
        name="success",
    ),
    path("dele", views.delet,),

    path(
    "<uuid:cart_id>/complete-payment/",
    views.customer_pay_cart_view,
    name="pay-cart",
    ),

    path(
    "<uuid:cart_id>/complete-payment/",
    views.customer_pay_cart_view,
    name="complete-payment",
    ),


    path(
    "<uuid:cart_id>/addresses/",
    views.address_list_view,
    name="address-list",
    ),
    path(
        "<uuid:cart_id>/addresses/add/",
    views.add_address_view,
    name="address-add",
    ),
    path(
    "<uuid:cart_id>/addresses/<int:address_id>/edit/",
    views.edit_address_view,
    name="address-edit",
    ),
    path(
    "<uuid:cart_id>/addresses/<int:address_id>/select/",
    views.select_address_view,
    name="address-select",
    ),

    path(
    "<uuid:cart_id>/customer-address/add/",
    views.add_customer_address_view,
    name="add-customer-address",
    ),

    path(
    "<uuid:cart_id>/customer-address/<int:address_id>/edit/",
    views.edit_customer_address_view,
    name="edit-customer-address",
    ),

    path(
    "<uuid:cart_id>/customer-addresses/",
    views.customer_address_list_view,
    name="customer-address-list",
    ),

    path(
    "<uuid:cart_id>/customer-address/<int:address_id>/select/",
    views.select_customer_address_view,
    name="select-customer-address",
    ),

    path(
    "<uuid:cart_id>/customer-address/<int:address_id>/delete/",
    views.delete_customer_address_view,
    name="delete-customer-address",
),

    path(
    "<uuid:cart_id>/addresses/<int:address_id>/delete/",
    views.delete_address_view,
    name="address-delete",
),

]