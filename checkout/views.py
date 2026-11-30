from decimal import Decimal
from django.conf import settings
from django.contrib import messages
from django.db import transaction
from django.shortcuts import redirect, render
from django.urls import reverse
import stripe

from bag.utils import get_bag_details

from .forms import CheckoutForm
from .models import Order, OrderItem


def checkout(request):
    """Display checkout form and create pending orders."""
    bag = request.session.get("bag", {})

    if not bag:
        messages.error(request, "Your shopping bag is empty.")
        return redirect("bag_detail")

    try:
        bag_details = get_bag_details(bag)
    except ValueError:
        messages.error(
            request,
            "Some items in your bag are unavailable. "
            "Please review your shopping bag.",
        )
        return redirect("bag_detail")

    if request.method == "POST":
        form = CheckoutForm(request.POST)

        if form.is_valid():
            with transaction.atomic():
                order = form.save(commit=False)

                if request.user.is_authenticated:
                    order.customer = getattr(
                        request.user,
                        "customer_profile",
                        None,
                    )

                order.order_total = bag_details["total"]
                order.delivery_cost = Decimal("0.00")
                order.grand_total = order.order_total
                order.status = Order.Status.PENDING
                order.save()

                for item in bag_details["items"]:
                    OrderItem.objects.create(
                        order=order,
                        product=item["product"],
                        product_name=item["product"].name,
                        quantity=item["quantity"],
                        price=item["product"].price,
                    )

            stripe.api_key = settings.STRIPE_SECRET_KEY

            line_items = []

            for item in bag_details["items"]:
                product = item["product"]

                line_items.append(
                    {
                        "price_data": {
                            "currency": "gbp",
                            "product_data": {
                                "name": product.name,
                            },
                            "unit_amount": int(
                                product.price * 100
                            ),
                        },
                        "quantity": item["quantity"],
                    }
                )

            stripe_session = stripe.checkout.Session.create(
                mode="payment",
                line_items=line_items,
                client_reference_id=str(order.order_number),
                success_url=(
                    request.build_absolute_uri(
                        reverse("checkout_success")
                    )
                    + "?session_id={CHECKOUT_SESSION_ID}"
                ),
                cancel_url=request.build_absolute_uri(
                    reverse("checkout_cancel")
                ),
            )

            order.stripe_session_id = stripe_session.id
            order.save(update_fields=["stripe_session_id"])

            request.session["checkout_order_id"] = order.pk
            request.session["checkout_bag"] = bag.copy()

            return redirect(stripe_session.url)
    else:
        initial = {}

        if request.user.is_authenticated:
            initial["email"] = request.user.email

            profile = getattr(
                request.user,
                "customer_profile",
                None,
            )

            if profile is not None:
                address = profile.delivery_addresses.filter(
                    is_default=True,
                ).first()

                if address is not None:
                    initial.update({
                        "full_name": address.full_name,
                        "address_line_1": address.address_line_1,
                        "address_line_2": address.address_line_2,
                        "city": address.city,
                        "county": address.county,
                        "postcode": address.postcode,
                        "phone_number": address.phone_number,
                    })

        form = CheckoutForm(initial=initial)

    context = {
        "form": form,
        "items": bag_details["items"],
        "total": bag_details["total"],
    }

    return render(
        request,
        "checkout/checkout.html",
        context,
    )


def checkout_success(request):
    """Clear the bag only after a verified Stripe payment."""
    stripe_session_id = request.GET.get("session_id")
    checkout_order_id = request.session.get("checkout_order_id")
    checkout_bag = request.session.get("checkout_bag")

    payment_confirmed = False
    order_number = None

    if stripe_session_id and checkout_order_id:
        order = Order.objects.filter(
            pk=checkout_order_id,
            stripe_session_id=stripe_session_id,
            status=Order.Status.PAID,
        ).first()

        if order is not None:
            payment_confirmed = True
            order_number = order.order_number

            if (
                checkout_bag is not None
                and request.session.get("bag", {}) == checkout_bag
            ):
                request.session.pop("bag", None)

    return render(
        request,
        "checkout/success.html",
        {
            "payment_confirmed": payment_confirmed,
            "order_number": order_number,
        },
    )


def checkout_cancel(request):
    """Display the page when Stripe Checkout is cancelled."""
    return render(request, "checkout/cancel.html")
