import logging
from decimal import Decimal

from django.conf import settings
from django.contrib import messages
from django.db import transaction
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
import stripe

from bag.utils import get_bag_details

from .forms import CheckoutForm
from .models import Order, OrderItem


logger = logging.getLogger(__name__)


def _order_matches_checkout(order, form, bag_details):
    """Check whether an existing order matches current checkout details."""
    for field in form.Meta.fields:
        if getattr(order, field) != form.cleaned_data[field]:
            return False

    if order.grand_total != bag_details["total"]:
        return False

    existing_items = sorted(
        (
            item.product_id,
            item.product_name,
            item.quantity,
            item.price,
        )
        for item in order.items.all()
    )

    current_items = sorted(
        (
            item["product"].pk,
            item["product"].name,
            item["quantity"],
            item["product"].price,
        )
        for item in bag_details["items"]
    )

    return existing_items == current_items


def _reuse_checkout_session(request, profile, form, bag_details):
    """Reuse a matching open session or expire an outdated session."""
    checkout_order_id = request.session.get("checkout_order_id")

    if not checkout_order_id:
        return None

    order = Order.objects.filter(
        pk=checkout_order_id,
        customer=profile,
    ).prefetch_related("items").first()

    if order is None or not order.stripe_session_id:
        return None

    if order.status == Order.Status.PAID:
        return redirect(
            reverse("checkout_success")
            + f"?session_id={order.stripe_session_id}"
        )

    if order.status == Order.Status.STOCK_ISSUE:
        form.add_error(
            None,
            "Your previous payment requires review. "
            "Please contact us before paying again.",
        )
        return None

    if order.status != Order.Status.PENDING:
        return None

    stripe_session = stripe.checkout.Session.retrieve(
        order.stripe_session_id
    )

    if (
        stripe_session.payment_status == "paid"
        or stripe_session.status == "complete"
    ):
        return redirect(
            reverse("checkout_success")
            + f"?session_id={order.stripe_session_id}"
        )

    if stripe_session.status == "open":
        if _order_matches_checkout(order, form, bag_details):
            return redirect(stripe_session.url)

        stripe_session = stripe.checkout.Session.expire(
            order.stripe_session_id
        )

    if stripe_session.status == "expired":
        Order.objects.filter(
            pk=order.pk,
            status=Order.Status.PENDING,
        ).update(status=Order.Status.EXPIRED)

        return None

    form.add_error(
        None,
        "Unable to verify your previous payment session. "
        "Please try again.",
    )

    return None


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

    profile = None
    saved_addresses = []
    selected_address = None

    if request.user.is_authenticated:
        profile = getattr(
            request.user,
            "customer_profile",
            None,
        )

        if profile is not None:
            saved_addresses = profile.delivery_addresses.all()

    if request.method == "POST":
        form = CheckoutForm(request.POST)

        if form.is_valid():
            stripe.api_key = settings.STRIPE_SECRET_KEY

            try:
                existing_response = _reuse_checkout_session(
                    request,
                    profile,
                    form,
                    bag_details,
                )

            except stripe.StripeError:
                logger.exception(
                    "Failed to verify existing Stripe Checkout Session"
                )

                form.add_error(
                    None,
                    "Unable to verify your previous payment session. "
                    "Please try again.",
                )

            else:
                if existing_response is not None:
                    return existing_response

        if form.is_valid():
            with transaction.atomic():
                order = form.save(commit=False)

                if request.user.is_authenticated:
                    order.customer = profile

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

            try:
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

            except stripe.StripeError:
                logger.exception(
                    "Failed to create Stripe Checkout Session "
                    "for order %s",
                    order.order_number,
                )

                order.delete()

                form.add_error(
                    None,
                    "Unable to start payment. Please try again.",
                )

            else:
                order.stripe_session_id = stripe_session.id
                order.save(update_fields=["stripe_session_id"])

                request.session["checkout_order_id"] = order.pk
                request.session["checkout_bag"] = bag.copy()

                return redirect(stripe_session.url)
    else:
        initial = {}
        address_id = request.GET.get("address")

        if request.user.is_authenticated:
            initial["email"] = request.user.email

            if address_id:
                if (
                    profile is None
                    or not address_id.isascii()
                    or not address_id.isdecimal()
                    or len(address_id) > 19
                    or int(address_id) > 9223372036854775807
                ):
                    raise Http404("Delivery address not found.")

                selected_address = get_object_or_404(
                    saved_addresses,
                    pk=address_id,
                )

            elif profile is not None:
                selected_address = saved_addresses.filter(
                    is_default=True,
                ).first()

            if selected_address is not None:
                initial.update({
                    "full_name": selected_address.full_name,
                    "address_line_1": selected_address.address_line_1,
                    "address_line_2": selected_address.address_line_2,
                    "city": selected_address.city,
                    "county": selected_address.county,
                    "postcode": selected_address.postcode,
                    "phone_number": selected_address.phone_number,
                })

        if not address_id:
            previous_order = Order.objects.filter(
                pk=request.session.get("checkout_order_id"),
                customer=profile,
                status__in=[
                    Order.Status.PENDING,
                    Order.Status.CANCELLED,
                    Order.Status.EXPIRED,
                ],
            ).first()

            if previous_order is not None:
                initial.update({
                    field: getattr(previous_order, field)
                    for field in CheckoutForm.Meta.fields
                })

                selected_address = None

                for address in saved_addresses:
                    if all(
                        getattr(address, field) == initial[field]
                        for field in (
                            "full_name",
                            "address_line_1",
                            "address_line_2",
                            "city",
                            "county",
                            "postcode",
                            "phone_number",
                        )
                    ):
                        selected_address = address
                        break

        form = CheckoutForm(initial=initial)

    saved_addresses_data = {
        str(address.pk): {
            "full_name": address.full_name,
            "address_line_1": address.address_line_1,
            "address_line_2": address.address_line_2,
            "city": address.city,
            "county": address.county,
            "postcode": address.postcode,
            "phone_number": address.phone_number,
        }
        for address in saved_addresses
    }

    context = {
        "form": form,
        "items": bag_details["items"],
        "total": bag_details["total"],
        "saved_addresses": saved_addresses,
        "selected_address": selected_address,
        "saved_addresses_data": saved_addresses_data,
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

                request.session.pop("checkout_order_id", None)
                request.session.pop("checkout_bag", None)

                request.session["confirmed_checkout_order_id"] = order.pk

    elif stripe_session_id:
        order = Order.objects.filter(
            pk=request.session.get("confirmed_checkout_order_id"),
            stripe_session_id=stripe_session_id,
            status=Order.Status.PAID,
        ).first()

        if order is not None:
            payment_confirmed = True
            order_number = order.order_number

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
    return render(
        request,
        "checkout/cancel.html",
    )
