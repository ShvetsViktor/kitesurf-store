from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from checkout.models import Order


class OrderHistoryTests(TestCase):
    """Test customer order history functionality."""

    def setUp(self):
        self.user = get_user_model().objects.create_user(
            username="customer",
            email="customer@example.com",
            password="TestPassword123!",
        )

        self.other_user = get_user_model().objects.create_user(
            username="other_customer",
            email="other@example.com",
            password="TestPassword123!",
        )

    def create_order(self, customer=None):
        """Create an order for testing order history."""
        return Order.objects.create(
            customer=customer,
            full_name="Test Customer",
            email=self.user.email,
            address_line_1="10 Test Street",
            city="Chorley",
            postcode="PR6 7AA",
            order_total=Decimal("100.00"),
            delivery_cost=Decimal("0.00"),
            grand_total=Decimal("100.00"),
            status=Order.Status.PAID,
        )

    def test_order_history_requires_login(self):
        """Verify anonymous users are redirected to login."""
        url = reverse("order_history")

        response = self.client.get(url)

        self.assertRedirects(
            response,
            f"{reverse('account_login')}?next={url}",
        )

    def test_order_history_displays_only_own_orders(self):
        """Verify customers cannot see other or guest orders."""
        own_order = self.create_order(
            customer=self.user.customer_profile,
        )

        other_order = self.create_order(
            customer=self.other_user.customer_profile,
        )

        guest_order = self.create_order()

        self.client.force_login(self.user)

        response = self.client.get(reverse("order_history"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, own_order.order_number)
        self.assertNotContains(response, other_order.order_number)
        self.assertNotContains(response, guest_order.order_number)

    def test_order_history_displays_newest_orders_first(self):
        """Verify orders are sorted from newest to oldest."""
        older_order = self.create_order(
            customer=self.user.customer_profile,
        )

        newer_order = self.create_order(
            customer=self.user.customer_profile,
        )

        self.client.force_login(self.user)

        response = self.client.get(reverse("order_history"))

        self.assertEqual(
            list(response.context["orders"]),
            [newer_order, older_order],
        )

    def test_order_history_displays_empty_message(self):
        """Verify customers receive feedback when no orders exist."""
        self.client.force_login(self.user)

        response = self.client.get(reverse("order_history"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            "You have not placed any orders yet.",
        )
