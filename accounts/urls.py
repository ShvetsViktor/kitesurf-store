from django.urls import path

from . import views


urlpatterns = [
    path("profile/", views.customer_profile, name="customer_profile"),
    path(
        "addresses/add/",
        views.address_create,
        name="address_create",
    ),
    path(
        "addresses/",
        views.address_list,
        name="address_list",
    ),
    path(
        "addresses/<int:pk>/edit/",
        views.address_update,
        name="address_update",
    ),
    path(
        "addresses/<int:pk>/delete/",
        views.address_delete,
        name="address_delete",
    ),
    path(
        "addresses/<int:pk>/set-default/",
        views.address_set_default,
        name="address_set_default",
    ),
    path(
        "delete/",
        views.account_delete,
        name="account_delete",
    ),
    path(
        "orders/",
        views.order_history,
        name="order_history",
    ),
    path(
        "orders/<str:order_number>/",
        views.order_detail,
        name="order_detail",
    ),
]
