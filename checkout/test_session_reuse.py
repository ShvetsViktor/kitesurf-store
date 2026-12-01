from decimal import Decimal
from unittest.mock import patch

from django.test import TestCase
from django.urls import reverse

from checkout.models import Order, OrderItem
from products.models import Category, Product


class CheckoutSessionReuseTests(TestCase):
    """Test reuse of existing Stripe Checkout Sessions."""

    @classmethod
    def setUpTestData(cls):
        category = Category.objects.create(
            name="Kites",
            slug="session-reuse-kites",
        )

        cls.product = Product.objects.create(
            category=category,
            sku="SESSION-REUSE-001",
            name="Test Kite",
            description="Test product",
            price=Decimal("150.00"),
            stock=5,
            is_active=True,
        )

    def setUp(self):
        self.url = reverse("checkout")

        self.checkout_data = {
            "full_name": "John Smith",
            "email": "john@example.com",
            "phone_number": "07123456789",
            "address_line_1": "10 High Street",
            "address_line_2": "",
            "city": "Manchester",
            "county": "Greater Manchester",
            "postcode": "M1 1AA",
        }

        session = self.client.session
        session["bag"] = {str(self.product.pk): 2}
        session.save()

    @patch("checkout.views.stripe.checkout.Session.retrieve")
    @patch("checkout.views.stripe.checkout.Session.create")
    def test_repeated_checkout_reuses_existing_session(
        self,
        mock_create,
        mock_retrieve,
    ):
        """Reuse an open session without creating another order."""
        mock_create.return_value.id = "cs_test_original"
        mock_create.return_value.url = (
            "https://checkout.stripe.com/original"
        )

        mock_retrieve.return_value.status = "open"
        mock_retrieve.return_value.payment_status = "unpaid"
        mock_retrieve.return_value.url = (
            "https://checkout.stripe.com/original"
        )

        first_response = self.client.post(
            self.url,
            self.checkout_data,
        )

        second_response = self.client.post(
            self.url,
            self.checkout_data,
        )

        self.assertEqual(first_response.status_code, 302)
        self.assertEqual(second_response.status_code, 302)
        self.assertEqual(first_response.url, second_response.url)

        self.assertEqual(Order.objects.count(), 1)
        self.assertEqual(OrderItem.objects.count(), 1)

        mock_create.assert_called_once()
        mock_retrieve.assert_called_once_with(
            "cs_test_original"
        )

    @patch("checkout.views.stripe.checkout.Session.expire")
    @patch("checkout.views.stripe.checkout.Session.retrieve")
    @patch("checkout.views.stripe.checkout.Session.create")
    def test_changed_checkout_details_create_new_session(
        self,
        mock_create,
        mock_retrieve,
        mock_expire,
    ):
        """Replace the open session when delivery details change."""
        mock_create.return_value.id = "cs_test_original"
        mock_create.return_value.url = (
            "https://checkout.stripe.com/original"
        )

        self.client.post(self.url, self.checkout_data)

        mock_retrieve.return_value.status = "open"
        mock_retrieve.return_value.payment_status = "unpaid"

        mock_expire.return_value.status = "expired"

        mock_create.return_value.id = "cs_test_updated"
        mock_create.return_value.url = (
            "https://checkout.stripe.com/updated"
        )

        self.checkout_data["address_line_1"] = "20 Market Street"

        response = self.client.post(
            self.url,
            self.checkout_data,
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(
            response.url,
            "https://checkout.stripe.com/updated",
        )

        self.assertEqual(Order.objects.count(), 2)

        self.assertEqual(
            Order.objects.get(
                stripe_session_id="cs_test_original",
            ).status,
            Order.Status.EXPIRED,
        )

        self.assertEqual(
            Order.objects.get(
                stripe_session_id="cs_test_updated",
            ).address_line_1,
            "20 Market Street",
        )

        mock_expire.assert_called_once_with(
            "cs_test_original"
        )

        self.assertEqual(mock_create.call_count, 2)

    @patch("checkout.views.stripe.checkout.Session.retrieve")
    @patch("checkout.views.stripe.checkout.Session.create")
    def test_expired_session_is_not_reused(
        self,
        mock_create,
        mock_retrieve,
    ):
        """Create a new session when the previous one has expired."""
        mock_create.return_value.id = "cs_test_original"
        mock_create.return_value.url = (
            "https://checkout.stripe.com/original"
        )

        self.client.post(self.url, self.checkout_data)

        mock_retrieve.return_value.status = "expired"
        mock_retrieve.return_value.payment_status = "unpaid"

        mock_create.return_value.id = "cs_test_new"
        mock_create.return_value.url = (
            "https://checkout.stripe.com/new"
        )

        response = self.client.post(
            self.url,
            self.checkout_data,
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(
            response.url,
            "https://checkout.stripe.com/new",
        )

        self.assertEqual(Order.objects.count(), 2)

        self.assertEqual(
            Order.objects.get(
                stripe_session_id="cs_test_original",
            ).status,
            Order.Status.EXPIRED,
        )

        self.assertEqual(mock_create.call_count, 2)

    @patch("checkout.views.stripe.checkout.Session.expire")
    @patch("checkout.views.stripe.checkout.Session.retrieve")
    @patch("checkout.views.stripe.checkout.Session.create")
    def test_changed_product_price_creates_new_session(
        self,
        mock_create,
        mock_retrieve,
        mock_expire,
    ):
        """Prevent reuse of a session containing outdated prices."""
        mock_create.return_value.id = "cs_test_original"
        mock_create.return_value.url = (
            "https://checkout.stripe.com/original"
        )

        self.client.post(self.url, self.checkout_data)

        self.product.price = Decimal("200.00")
        self.product.save(update_fields=["price"])

        mock_retrieve.return_value.status = "open"
        mock_retrieve.return_value.payment_status = "unpaid"

        mock_expire.return_value.status = "expired"

        mock_create.return_value.id = "cs_test_updated_price"
        mock_create.return_value.url = (
            "https://checkout.stripe.com/updated-price"
        )

        response = self.client.post(
            self.url,
            self.checkout_data,
        )

        self.assertEqual(response.status_code, 302)

        order = Order.objects.get(
            stripe_session_id="cs_test_updated_price",
        )

        self.assertEqual(
            order.grand_total,
            Decimal("400.00"),
        )

        self.assertEqual(
            order.items.get().price,
            Decimal("200.00"),
        )

        mock_expire.assert_called_once_with(
            "cs_test_original"
        )

        self.assertEqual(mock_create.call_count, 2)
