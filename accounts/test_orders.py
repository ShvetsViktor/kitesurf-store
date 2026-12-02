from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from checkout.models import Order, OrderItem
from products.models import Category, Product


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

    def test_profile_contains_order_history_link(self):
        """Verify customers can access order history from their profile."""
        self.client.force_login(self.user)

        response = self.client.get(reverse("customer_profile"))

        history_url = reverse("order_history")

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            f'href="{history_url}"',
        )


class OrderDetailTests(TestCase):
    """Test customer order details and access restrictions."""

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

        self.order = self.create_order(
            customer=self.user.customer_profile,
        )

    def create_order(self, customer=None):
        """Create an order for testing order details."""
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

    def test_order_detail_requires_login(self):
        """Verify anonymous users are redirected to login."""
        url = reverse(
            "order_detail",
            args=[self.order.order_number],
        )

        response = self.client.get(url)

        self.assertRedirects(
            response,
            f"{reverse('account_login')}?next={url}",
        )

    def test_customer_can_view_own_order(self):
        """Verify customers can view their own order details."""
        self.client.force_login(self.user)

        response = self.client.get(
            reverse(
                "order_detail",
                args=[self.order.order_number],
            )
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.order.order_number)
        self.assertContains(response, self.order.full_name)
        self.assertContains(response, self.order.email)
        self.assertContains(response, self.order.address_line_1)
        self.assertContains(response, self.order.city)
        self.assertContains(response, self.order.postcode)
        self.assertContains(response, "Paid")
        self.assertContains(response, "£100.00")

    def test_customer_cannot_view_another_customers_order(self):
        """Verify direct access to another customer's order is denied."""
        self.client.force_login(self.other_user)

        response = self.client.get(
            reverse(
                "order_detail",
                args=[self.order.order_number],
            )
        )

        self.assertEqual(response.status_code, 404)

    def test_customer_cannot_view_guest_order(self):
        """Verify matching email does not grant access to guest orders."""
        guest_order = self.create_order()

        self.client.force_login(self.user)

        response = self.client.get(
            reverse(
                "order_detail",
                args=[guest_order.order_number],
            )
        )

        self.assertEqual(response.status_code, 404)

    def test_nonexistent_order_returns_404(self):
        """Verify nonexistent orders return a 404 response."""
        self.client.force_login(self.user)

        response = self.client.get(
            reverse(
                "order_detail",
                args=["0" * 32],
            )
        )

        self.assertEqual(response.status_code, 404)

    def test_order_detail_displays_historical_product_information(self):
        """Verify order details preserve purchased product data."""
        category = Category.objects.create(
            name="Boards",
            slug="boards",
        )

        product = Product.objects.create(
            category=category,
            sku="BOARD-001",
            name="Original Board",
            description="Test product description",
            price=Decimal("50.00"),
            stock=5,
            is_active=True,
        )

        OrderItem.objects.create(
            order=self.order,
            product=product,
            product_name="Original Board",
            quantity=2,
            price=Decimal("50.00"),
        )

        product.name = "Updated Board"
        product.price = Decimal("75.00")
        product.save(update_fields=["name", "price"])

        self.client.force_login(self.user)

        response = self.client.get(
            reverse(
                "order_detail",
                args=[self.order.order_number],
            )
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Original Board")
        self.assertContains(response, "£50.00")
        self.assertContains(response, "£100.00")
        self.assertNotContains(response, "Updated Board")
        self.assertNotContains(response, "£75.00")

        item = response.context["order"].items.get()

        self.assertEqual(item.quantity, 2)

    def test_order_history_contains_order_detail_link(self):
        """Verify customers can open order details from order history."""
        self.client.force_login(self.user)

        response = self.client.get(reverse("order_history"))

        detail_url = reverse(
            "order_detail",
            args=[self.order.order_number],
        )

        self.assertContains(
            response,
            f'href="{detail_url}"',
        )
