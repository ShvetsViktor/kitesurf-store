import logging

from django.conf import settings
from django.core.mail import send_mail
from django.template.loader import render_to_string

from .models import Order


logger = logging.getLogger(__name__)


def send_order_confirmation(order_id):
    """Email the customer after successful payment confirmation."""
    try:
        order = Order.objects.prefetch_related("items").get(
            pk=order_id,
            status=Order.Status.PAID,
        )

        subject = f"KiteSurf Store - Order {order.order_number}"

        message = render_to_string(
            "checkout/emails/order_confirmation.txt",
            {"order": order},
        )

        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[order.email],
        )

    except Exception:
        logger.exception(
            "Failed to send confirmation email for order %s",
            order_id,
        )
