from decimal import Decimal
from unittest.mock import patch
import stripe

from django.test import TestCase
from django.urls import reverse

from checkout.models import Order, OrderItem
from products.models import Category, Product


class StripeWebhookTests(TestCase):
    """Test Stripe webhook payment confirmation."""

    @patch("checkout.webhooks.stripe.Webhook.construct_event")
    def test_paid_checkout_session_marks_order_paid(self, mock_event):
        """Mark a pending order as paid after verified Stripe payment."""
        order = Order.objects.create(
            full_name="John Smith",
            email="john@example.com",
            address_line_1="10 High Street",
            city="Manchester",
            postcode="M1 1AA",
            order_total=Decimal("150.00"),
            delivery_cost=Decimal("0.00"),
            grand_total=Decimal("150.00"),
            status=Order.Status.PENDING,
            stripe_session_id="cs_test_123",
        )

        mock_event.return_value = {
            "type": "checkout.session.completed",
            "data": {
                "object": {
                    "id": "cs_test_123",
                    "payment_status": "paid",
                    "amount_total": 15000,
                    "currency": "gbp",
                }
            },
        }

        response = self.client.post(
            reverse("stripe_webhook"),
            data=b'{"test": true}',
            content_type="application/json",
            HTTP_STRIPE_SIGNATURE="test_signature",
        )

        self.assertEqual(response.status_code, 200)

        order.refresh_from_db()

        self.assertEqual(order.status, Order.Status.PAID)

    @patch("checkout.webhooks.stripe.Webhook.construct_event")
    def test_invalid_signature_rejected(self, mock_event):
        """Reject webhook requests with invalid Stripe signatures."""
        mock_event.side_effect = stripe.error.SignatureVerificationError(
            "Invalid signature",
            "test_signature",
        )

        response = self.client.post(
            reverse("stripe_webhook"),
            data=b'{"test": true}',
            content_type="application/json",
            HTTP_STRIPE_SIGNATURE="invalid_signature",
        )

        self.assertEqual(response.status_code, 400)

    @patch("checkout.webhooks.stripe.Webhook.construct_event")
    def test_invalid_payment_does_not_confirm_order(self, mock_event):
        """Reject incorrect amounts, currencies and unpaid sessions."""
        order = Order.objects.create(
            full_name="John Smith",
            email="john@example.com",
            address_line_1="10 High Street",
            city="Manchester",
            postcode="M1 1AA",
            order_total=Decimal("150.00"),
            delivery_cost=Decimal("0.00"),
            grand_total=Decimal("150.00"),
            stripe_session_id="cs_test_invalid_payment",
        )

        scenarios = (
            (10000, "gbp", "paid", 400),
            (15000, "usd", "paid", 400),
            (15000, "gbp", "unpaid", 200),
        )

        for amount, currency, payment_status, expected_status in scenarios:
            with self.subTest(
                amount=amount,
                currency=currency,
                payment_status=payment_status,
            ):
                mock_event.return_value = {
                    "type": "checkout.session.completed",
                    "data": {
                        "object": {
                            "id": order.stripe_session_id,
                            "payment_status": payment_status,
                            "amount_total": amount,
                            "currency": currency,
                        }
                    },
                }

                response = self.client.post(
                    reverse("stripe_webhook"),
                    data=b'{"test": true}',
                    content_type="application/json",
                    HTTP_STRIPE_SIGNATURE="test_signature",
                )

                order.refresh_from_db()

                self.assertEqual(response.status_code, expected_status)
                self.assertEqual(order.status, Order.Status.PENDING)

    @patch("checkout.webhooks.stripe.Webhook.construct_event")
    def test_duplicate_webhook_does_not_reprocess_order(self, mock_event):
        """Keep an already paid order unchanged on duplicate events."""
        order = Order.objects.create(
            full_name="John Smith",
            email="john@example.com",
            address_line_1="10 High Street",
            city="Manchester",
            postcode="M1 1AA",
            order_total=Decimal("150.00"),
            delivery_cost=Decimal("0.00"),
            grand_total=Decimal("150.00"),
            status=Order.Status.PAID,
            stripe_session_id="cs_test_duplicate",
        )

        mock_event.return_value = {
            "type": "checkout.session.completed",
            "data": {
                "object": {
                    "id": "cs_test_duplicate",
                    "payment_status": "paid",
                    "amount_total": 15000,
                    "currency": "gbp",
                }
            },
        }

        response = self.client.post(
            reverse("stripe_webhook"),
            data=b'{"test": true}',
            content_type="application/json",
            HTTP_STRIPE_SIGNATURE="test_signature",
        )

        order.refresh_from_db()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(order.status, Order.Status.PAID)

    @patch("checkout.webhooks.stripe.Webhook.construct_event")
    def test_webhook_handles_real_stripe_session_object(self, mock_event):
        """Handle Stripe Session objects returned by the Stripe SDK."""
        order = Order.objects.create(
            full_name="John Smith",
            email="john@example.com",
            address_line_1="10 High Street",
            city="Manchester",
            postcode="M1 1AA",
            order_total=Decimal("150.00"),
            delivery_cost=Decimal("0.00"),
            grand_total=Decimal("150.00"),
            status=Order.Status.PENDING,
            stripe_session_id="cs_test_stripe_object",
        )

        mock_event.return_value = {
            "type": "checkout.session.completed",
            "data": {
                "object": stripe.checkout.Session.construct_from(
                    {
                        "id": "cs_test_stripe_object",
                        "payment_status": "paid",
                        "amount_total": 15000,
                        "currency": "gbp",
                    },
                    "sk_test_dummy",
                )
            },
        }

        response = self.client.post(
            reverse("stripe_webhook"),
            data=b'{"test": true}',
            content_type="application/json",
            HTTP_STRIPE_SIGNATURE="test_signature",
        )

        order.refresh_from_db()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(order.status, Order.Status.PAID)

    @patch("checkout.webhooks.stripe.Webhook.construct_event")
    def test_paid_webhook_reduces_product_stock(self, mock_event):
        """Reduce product stock after successful Stripe payment."""
        category = Category.objects.create(
            name="Kites",
            slug="kites",
        )

        product = Product.objects.create(
            category=category,
            sku="KITE-STOCK-001",
            name="Test Kite",
            description="Test description",
            price=Decimal("150.00"),
            stock=10,
            is_active=True,
        )

        order = Order.objects.create(
            full_name="John Smith",
            email="john@example.com",
            address_line_1="10 High Street",
            city="Manchester",
            postcode="M1 1AA",
            order_total=Decimal("300.00"),
            delivery_cost=Decimal("0.00"),
            grand_total=Decimal("300.00"),
            status=Order.Status.PENDING,
            stripe_session_id="cs_test_stock",
        )

        OrderItem.objects.create(
            order=order,
            product=product,
            product_name=product.name,
            quantity=2,
            price=product.price,
        )

        mock_event.return_value = {
            "type": "checkout.session.completed",
            "data": {
                "object": {
                    "id": "cs_test_stock",
                    "payment_status": "paid",
                    "amount_total": 30000,
                    "currency": "gbp",
                }
            },
        }

        response = self.client.post(
            reverse("stripe_webhook"),
            data=b'{"test": true}',
            content_type="application/json",
            HTTP_STRIPE_SIGNATURE="test_signature",
        )

        product.refresh_from_db()
        order.refresh_from_db()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(order.status, Order.Status.PAID)
        self.assertEqual(product.stock, 8)

    @patch("checkout.webhooks.stripe.Webhook.construct_event")
    def test_duplicate_webhook_does_not_reduce_stock_twice(self, mock_event):
        """Do not reduce stock again when Stripe repeats a paid webhook."""
        category = Category.objects.create(
            name="Kites",
            slug="kites",
        )

        product = Product.objects.create(
            category=category,
            sku="KITE-DUPLICATE-001",
            name="Test Kite",
            description="Test description",
            price=Decimal("150.00"),
            stock=10,
            is_active=True,
        )

        order = Order.objects.create(
            full_name="John Smith",
            email="john@example.com",
            address_line_1="10 High Street",
            city="Manchester",
            postcode="M1 1AA",
            order_total=Decimal("300.00"),
            delivery_cost=Decimal("0.00"),
            grand_total=Decimal("300.00"),
            status=Order.Status.PENDING,
            stripe_session_id="cs_test_duplicate_stock",
        )

        OrderItem.objects.create(
            order=order,
            product=product,
            product_name=product.name,
            quantity=2,
            price=product.price,
        )

        mock_event.return_value = {
            "type": "checkout.session.completed",
            "data": {
                "object": {
                    "id": "cs_test_duplicate_stock",
                    "payment_status": "paid",
                    "amount_total": 30000,
                    "currency": "gbp",
                }
            },
        }

        url = reverse("stripe_webhook")

        for _ in range(2):
            response = self.client.post(
                url,
                data=b'{"test": true}',
                content_type="application/json",
                HTTP_STRIPE_SIGNATURE="test_signature",
            )
            self.assertEqual(response.status_code, 200)

        product.refresh_from_db()
        order.refresh_from_db()

        self.assertEqual(order.status, Order.Status.PAID)
        self.assertEqual(product.stock, 8)

    @patch("checkout.webhooks.stripe.Webhook.construct_event")
    def test_insufficient_stock_does_not_confirm_order(self, mock_event):
        """Do not confirm fulfilment when paid items exceed available stock."""
        category = Category.objects.create(
            name="Kites",
            slug="kites",
        )

        product = Product.objects.create(
            category=category,
            sku="KITE-LOW-STOCK-001",
            name="Test Kite",
            description="Test description",
            price=Decimal("150.00"),
            stock=2,
            is_active=True,
        )

        order = Order.objects.create(
            full_name="John Smith",
            email="john@example.com",
            address_line_1="10 High Street",
            city="Manchester",
            postcode="M1 1AA",
            order_total=Decimal("450.00"),
            delivery_cost=Decimal("0.00"),
            grand_total=Decimal("450.00"),
            status=Order.Status.PENDING,
            stripe_session_id="cs_test_insufficient_stock",
        )

        OrderItem.objects.create(
            order=order,
            product=product,
            product_name=product.name,
            quantity=3,
            price=product.price,
        )

        mock_event.return_value = {
            "type": "checkout.session.completed",
            "data": {
                "object": {
                    "id": "cs_test_insufficient_stock",
                    "payment_status": "paid",
                    "amount_total": 45000,
                    "currency": "gbp",
                }
            },
        }

        response = self.client.post(
            reverse("stripe_webhook"),
            data=b'{"test": true}',
            content_type="application/json",
            HTTP_STRIPE_SIGNATURE="test_signature",
        )

        product.refresh_from_db()
        order.refresh_from_db()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(order.status, Order.Status.STOCK_ISSUE)
        self.assertEqual(product.stock, 2)

    @patch("checkout.webhooks.stripe.Webhook.construct_event")
    def test_insufficient_stock_preserves_all_product_stock(
        self,
        mock_event,
    ):
        """Do not deduct any stock when one order item is unavailable."""
        category = Category.objects.create(
            name="Kites",
            slug="kites",
        )

        kite = Product.objects.create(
            category=category,
            sku="KITE-ATOMIC-001",
            name="Test Kite",
            description="Test description",
            price=Decimal("150.00"),
            stock=10,
            is_active=True,
        )

        board = Product.objects.create(
            category=category,
            sku="BOARD-ATOMIC-001",
            name="Test Board",
            description="Test description",
            price=Decimal("200.00"),
            stock=1,
            is_active=True,
        )

        order = Order.objects.create(
            full_name="John Smith",
            email="john@example.com",
            address_line_1="10 High Street",
            city="Manchester",
            postcode="M1 1AA",
            order_total=Decimal("900.00"),
            delivery_cost=Decimal("0.00"),
            grand_total=Decimal("900.00"),
            status=Order.Status.PENDING,
            stripe_session_id="cs_test_atomic_stock",
        )

        OrderItem.objects.create(
            order=order,
            product=kite,
            product_name=kite.name,
            quantity=2,
            price=kite.price,
        )

        OrderItem.objects.create(
            order=order,
            product=board,
            product_name=board.name,
            quantity=3,
            price=board.price,
        )

        mock_event.return_value = {
            "type": "checkout.session.completed",
            "data": {
                "object": {
                    "id": "cs_test_atomic_stock",
                    "payment_status": "paid",
                    "amount_total": 90000,
                    "currency": "gbp",
                }
            },
        }

        response = self.client.post(
            reverse("stripe_webhook"),
            data=b'{"test": true}',
            content_type="application/json",
            HTTP_STRIPE_SIGNATURE="test_signature",
        )

        kite.refresh_from_db()
        board.refresh_from_db()
        order.refresh_from_db()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(order.status, Order.Status.STOCK_ISSUE)
        self.assertEqual(kite.stock, 10)
        self.assertEqual(board.stock, 1)

    @patch("checkout.webhooks.stripe.Webhook.construct_event")
    def test_duplicate_order_items_do_not_oversell_stock(
        self,
        mock_event,
    ):
        """Check total required stock across duplicate order items."""
        category = Category.objects.create(
            name="Kites",
            slug="kites",
        )

        product = Product.objects.create(
            category=category,
            sku="KITE-DUPLICATE-001",
            name="Test Kite",
            description="Test description",
            price=Decimal("150.00"),
            stock=5,
            is_active=True,
        )

        order = Order.objects.create(
            full_name="John Smith",
            email="john@example.com",
            address_line_1="10 High Street",
            city="Manchester",
            postcode="M1 1AA",
            order_total=Decimal("900.00"),
            delivery_cost=Decimal("0.00"),
            grand_total=Decimal("900.00"),
            status=Order.Status.PENDING,
            stripe_session_id="cs_test_duplicate_items",
        )

        for _ in range(2):
            OrderItem.objects.create(
                order=order,
                product=product,
                product_name=product.name,
                quantity=3,
                price=product.price,
            )

        mock_event.return_value = {
            "type": "checkout.session.completed",
            "data": {
                "object": {
                    "id": "cs_test_duplicate_items",
                    "payment_status": "paid",
                    "amount_total": 90000,
                    "currency": "gbp",
                }
            },
        }

        response = self.client.post(
            reverse("stripe_webhook"),
            data=b'{"test": true}',
            content_type="application/json",
            HTTP_STRIPE_SIGNATURE="test_signature",
        )

        product.refresh_from_db()
        order.refresh_from_db()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(order.status, Order.Status.STOCK_ISSUE)
        self.assertEqual(product.stock, 5)
