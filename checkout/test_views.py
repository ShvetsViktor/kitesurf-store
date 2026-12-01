from decimal import Decimal

import stripe
from accounts.models import DeliveryAddress
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from unittest.mock import patch

from checkout.models import Order, OrderItem
from products.models import Category, Product


class CheckoutViewTests(TestCase):
    """Test checkout page and shopping bag validation."""

    @classmethod
    def setUpTestData(cls):
        cls.category = Category.objects.create(
            name="Kites",
            slug="checkout-kites",
        )
        cls.product = Product.objects.create(
            category=cls.category,
            sku="CHECKOUT-VIEW-001",
            name="Test Kite",
            description="Test product",
            price=Decimal("150.00"),
            stock=5,
            is_active=True,
        )

    def setUp(self):
        self.url = reverse("checkout")

    def set_bag(self, quantity):
        """Add a product to the session shopping bag."""
        session = self.client.session
        session["bag"] = {str(self.product.pk): quantity}
        session.save()

    def test_checkout_page_displays_form_and_total(self):
        """Display checkout form and server-calculated total."""
        self.set_bag(2)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            "checkout/checkout.html",
        )
        self.assertIn("form", response.context)
        self.assertEqual(
            response.context["total"],
            Decimal("300.00"),
        )

    def test_empty_bag_redirects_to_bag(self):
        """Prevent checkout with an empty shopping bag."""
        response = self.client.get(self.url)

        self.assertRedirects(
            response,
            reverse("bag_detail"),
        )

    def test_unavailable_product_redirects_to_bag(self):
        """Reject checkout when a product becomes unavailable."""
        self.set_bag(1)

        self.product.is_active = False
        self.product.save()

        response = self.client.get(self.url)

        self.assertRedirects(
            response,
            reverse("bag_detail"),
        )

    def test_insufficient_stock_redirects_to_bag(self):
        """Reject checkout when quantity exceeds stock."""
        self.set_bag(6)

        response = self.client.get(self.url)

        self.assertRedirects(
            response,
            reverse("bag_detail"),
        )

    def test_checkout_uses_current_database_price(self):
        """Use current product prices rather than session values."""
        self.set_bag(2)

        self.product.price = Decimal("200.00")
        self.product.save()

        response = self.client.get(self.url)

        self.assertEqual(
            response.context["total"],
            Decimal("400.00"),
        )

    @patch("checkout.views.stripe.checkout.Session.create")
    def test_valid_checkout_creates_pending_order(self, mock_create):
        """Create a pending order from valid checkout details."""
        mock_create.return_value.id = "cs_test_pending_order"
        mock_create.return_value.url = (
            "https://checkout.stripe.com/test-session"
        )
        self.set_bag(2)

        response = self.client.post(
            self.url,
            {
                "full_name": "John Smith",
                "email": "john@example.com",
                "phone_number": "07123456789",
                "address_line_1": "10 High Street",
                "address_line_2": "",
                "city": "Manchester",
                "county": "Greater Manchester",
                "postcode": "M1 1AA",
            },
        )

        self.assertEqual(Order.objects.count(), 1)

        order = Order.objects.get()

        self.assertEqual(order.status, Order.Status.PENDING)
        self.assertEqual(order.order_total, Decimal("300.00"))
        self.assertEqual(order.grand_total, Decimal("300.00"))
        self.assertEqual(order.delivery_cost, Decimal("0.00"))
        self.assertEqual(order.email, "john@example.com")

        self.assertEqual(OrderItem.objects.count(), 1)

        order_item = OrderItem.objects.get()

        self.assertEqual(order_item.order, order)
        self.assertEqual(order_item.product, self.product)
        self.assertEqual(order_item.quantity, 2)
        self.assertEqual(order_item.price, Decimal("150.00"))

        self.assertEqual(response.status_code, 302)

    def test_invalid_checkout_does_not_create_order(self):
        """Reject invalid delivery details without creating an order."""
        self.set_bag(1)

        response = self.client.post(
            self.url,
            {
                "full_name": "",
                "email": "invalid-email",
                "phone_number": "",
                "address_line_1": "",
                "city": "",
                "postcode": "INVALID",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Order.objects.count(), 0)
        self.assertEqual(OrderItem.objects.count(), 0)
        self.assertTrue(response.context["form"].errors)

    def test_checkout_revalidates_stock_on_post(self):
        """Prevent creating an order when stock is insufficient."""
        self.set_bag(6)

        response = self.client.post(
            self.url,
            {
                "full_name": "John Smith",
                "email": "john@example.com",
                "phone_number": "07123456789",
                "address_line_1": "10 High Street",
                "city": "Manchester",
                "postcode": "M1 1AA",
            },
        )

        self.assertRedirects(response, reverse("bag_detail"))
        self.assertEqual(Order.objects.count(), 0)

    @patch("checkout.views.stripe.checkout.Session.create")
    def test_valid_checkout_creates_stripe_session(self, mock_create):
        """Create Stripe Checkout Session for a valid order."""
        self.set_bag(2)

        mock_create.return_value.id = "cs_test_123"
        mock_create.return_value.url = (
            "https://checkout.stripe.com/test-session"
        )

        response = self.client.post(
            self.url,
            {
                "full_name": "John Smith",
                "email": "john@example.com",
                "phone_number": "07123456789",
                "address_line_1": "10 High Street",
                "address_line_2": "",
                "city": "Manchester",
                "county": "Greater Manchester",
                "postcode": "M1 1AA",
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(
            response.url,
            "https://checkout.stripe.com/test-session",
        )

        order = Order.objects.get()

        self.assertEqual(
            order.stripe_session_id,
            "cs_test_123",
        )
        self.assertEqual(
            order.status,
            Order.Status.PENDING,
        )

        mock_create.assert_called_once()
        stripe_params = mock_create.call_args.kwargs

        self.assertEqual(stripe_params["mode"], "payment")
        self.assertEqual(
            stripe_params["client_reference_id"],
            order.order_number,
        )
        self.assertEqual(
            stripe_params["line_items"],
            [
                {
                    "price_data": {
                        "currency": "gbp",
                        "product_data": {
                            "name": self.product.name,
                        },
                        "unit_amount": 15000,
                    },
                    "quantity": 2,
                },
            ],
        )

    @patch("checkout.views.stripe.checkout.Session.create")
    def test_stripe_api_error_preserves_bag_and_checkout_details(
        self,
        mock_create,
    ):
        """Handle Stripe API errors without losing checkout details."""
        self.set_bag(2)

        mock_create.side_effect = stripe.StripeError(
            "Stripe service unavailable"
        )

        response = self.client.post(
            self.url,
            {
                "full_name": "John Smith",
                "email": "john@example.com",
                "phone_number": "07123456789",
                "address_line_1": "10 High Street",
                "address_line_2": "",
                "city": "Manchester",
                "county": "Greater Manchester",
                "postcode": "M1 1AA",
            },
        )

        self.assertEqual(response.status_code, 200)

        self.assertTemplateUsed(
            response,
            "checkout/checkout.html",
        )

        self.assertContains(
            response,
            "Unable to start payment. Please try again.",
        )

        self.assertEqual(Order.objects.count(), 0)
        self.assertEqual(OrderItem.objects.count(), 0)

        self.assertEqual(
            self.client.session["bag"],
            {str(self.product.pk): 2},
        )

        self.assertEqual(
            response.context["form"]["email"].value(),
            "john@example.com",
        )

        self.assertEqual(
            response.context["form"]["address_line_1"].value(),
            "10 High Street",
        )

        self.product.refresh_from_db()
        self.assertEqual(self.product.stock, 5)

    def test_authenticated_checkout_prefills_email(self):
        """Prefill checkout email for an authenticated customer."""
        user = get_user_model().objects.create_user(
            username="checkout_customer",
            email="customer@example.com",
            password="TestPassword123!",
        )

        self.client.force_login(user)
        self.set_bag(1)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.context["form"]["email"].value(),
            user.email,
        )

    def test_checkout_prefills_default_delivery_address(self):
        """Prefill checkout with the customer's default delivery address."""
        user = get_user_model().objects.create_user(
            username="address_customer",
            email="customer@example.com",
            password="TestPassword123!",
        )

        address = DeliveryAddress.objects.create(
            profile=user.customer_profile,
            full_name="John Smith",
            address_line_1="10 High Street",
            address_line_2="Flat 2",
            city="Manchester",
            county="Greater Manchester",
            postcode="M1 1AA",
            phone_number="07123456789",
            is_default=True,
        )

        self.client.force_login(user)
        self.set_bag(1)

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)

        form = response.context["form"]

        fields = (
            "full_name",
            "address_line_1",
            "address_line_2",
            "city",
            "county",
            "postcode",
            "phone_number",
        )

        for field in fields:
            with self.subTest(field=field):
                self.assertEqual(
                    form[field].value(),
                    getattr(address, field),
                )

    def test_checkout_prefills_selected_delivery_address(self):
        """Prefill checkout with the selected saved address."""
        user = get_user_model().objects.create_user(
            username="address_customer",
            email="customer@example.com",
            password="TestPassword123!",
        )

        address = DeliveryAddress.objects.create(
            profile=user.customer_profile,
            full_name="John Smith",
            address_line_1="20 Market Street",
            city="Chorley",
            postcode="PR7 1AA",
            is_default=False,
        )

        self.client.force_login(user)
        self.set_bag(1)

        response = self.client.get(
            self.url,
            {"address": address.pk},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.context["form"]["address_line_1"].value(),
            address.address_line_1,
        )

    def test_checkout_rejects_another_customers_address(self):
        """Prevent customers from using another customer's address."""
        user = get_user_model().objects.create_user(
            username="checkout_customer",
            email="customer@example.com",
            password="TestPassword123!",
        )

        other_user = get_user_model().objects.create_user(
            username="other_customer",
            email="other@example.com",
            password="TestPassword123!",
        )

        address = DeliveryAddress.objects.create(
            profile=other_user.customer_profile,
            full_name="Other Customer",
            address_line_1="50 Private Street",
            city="Manchester",
            postcode="M1 1AA",
        )

        self.client.force_login(user)
        self.set_bag(1)

        response = self.client.get(
            self.url,
            {"address": address.pk},
        )

        self.assertEqual(response.status_code, 404)


class CheckoutReturnViewTests(TestCase):
    """Test return pages after Stripe Checkout."""

    def test_checkout_success_page(self):
        """Display a page after returning from Stripe Checkout."""
        response = self.client.get(reverse("checkout_success"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            "checkout/success.html",
        )

    def test_checkout_cancel_page(self):
        """Display a page when Stripe Checkout is cancelled."""
        response = self.client.get(reverse("checkout_cancel"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(
            response,
            "checkout/cancel.html",
        )
