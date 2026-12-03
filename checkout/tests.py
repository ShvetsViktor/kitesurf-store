from decimal import Decimal
from unittest.mock import patch

from django.core import mail
from django.contrib.auth import get_user_model
from django.test import TestCase, override_settings
from django.urls import reverse

from accounts.models import CustomerProfile
from checkout.models import Order, OrderItem
from products.models import Category, Product


class OrderModelTests(TestCase):
    """Test essential order behaviour."""

    def test_guest_order_defaults_to_pending(self):
        """A guest can have an order without a customer profile."""
        order = Order.objects.create(
            order_number="TEST-001",
            full_name="Guest Customer",
            email="guest@example.com",
            address_line_1="10 Test Street",
            city="Manchester",
            postcode="M1 1AA",
            order_total=Decimal("100.00"),
            delivery_cost=Decimal("0.00"),
            grand_total=Decimal("100.00"),
        )

        self.assertIsNone(order.customer)
        self.assertEqual(order.status, Order.Status.PENDING)

    def test_registered_order_links_to_customer_profile(self):
        """A registered customer's order references their profile."""
        user = get_user_model().objects.create_user(
            username="checkout_customer",
            email="customer@example.com",
            password="TestPassword123!",
        )
        profile = CustomerProfile.objects.get(user=user)

        order = Order.objects.create(
            customer=profile,
            order_number="TEST-002",
            full_name="Registered Customer",
            email=user.email,
            address_line_1="20 Test Street",
            city="Manchester",
            postcode="M1 2AB",
            order_total=Decimal("50.00"),
            delivery_cost=Decimal("0.00"),
            grand_total=Decimal("50.00"),
        )

        self.assertEqual(order.customer, profile)

    def test_order_item_preserves_purchase_details(self):
        """Order items retain their original names and prices."""
        category = Category.objects.create(
            name="Kites",
            slug="kites",
        )
        product = Product.objects.create(
            category=category,
            sku="KITE-001",
            name="Original Kite",
            description="Test kite",
            price=Decimal("450.00"),
            stock=5,
        )
        order = Order.objects.create(
            order_number="TEST-003",
            full_name="Guest Customer",
            email="guest@example.com",
            address_line_1="10 Test Street",
            city="Manchester",
            postcode="M1 1AA",
            order_total=Decimal("450.00"),
            delivery_cost=Decimal("0.00"),
            grand_total=Decimal("450.00"),
        )
        item = OrderItem.objects.create(
            order=order,
            product=product,
            product_name=product.name,
            quantity=1,
            price=product.price,
        )

        product.name = "Renamed Kite"
        product.price = Decimal("500.00")
        product.save()

        item.refresh_from_db()

        self.assertEqual(item.product_name, "Original Kite")
        self.assertEqual(item.price, Decimal("450.00"))


class CheckoutCancellationTests(TestCase):
    """Test behaviour when a customer returns
    from cancelled Stripe Checkout."""

    def setUp(self):
        """Create a product and pending order for cancellation tests."""
        category = Category.objects.create(
            name="Kites",
            slug="kites",
        )

        self.product = Product.objects.create(
            category=category,
            sku="CANCEL-KITE-001",
            name="Cancellation Test Kite",
            description="Test product",
            price=Decimal("250.00"),
            stock=5,
        )

        self.order = Order.objects.create(
            order_number="CANCEL-TEST-001",
            full_name="Test Customer",
            email="customer@example.com",
            address_line_1="10 Test Street",
            city="Manchester",
            postcode="M1 1AA",
            order_total=Decimal("250.00"),
            delivery_cost=Decimal("0.00"),
            grand_total=Decimal("250.00"),
        )

        OrderItem.objects.create(
            order=self.order,
            product=self.product,
            product_name=self.product.name,
            quantity=1,
            price=self.product.price,
        )

        session = self.client.session
        session["bag"] = {str(self.product.pk): 1}
        session.save()

    def test_checkout_cancel_displays_message(self):
        """Cancellation page explains that payment was not confirmed."""
        response = self.client.get(reverse("checkout_cancel"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Payment Cancelled")
        self.assertContains(response, "No payment has been confirmed.")

    def test_checkout_cancel_preserves_bag(self):
        """Returning from Stripe does not clear the shopping bag."""
        self.client.get(reverse("checkout_cancel"))

        bag = self.client.session["bag"]

        self.assertEqual(
            bag,
            {str(self.product.pk): 1},
        )

    def test_checkout_cancel_does_not_modify_order_or_stock(self):
        """Cancellation does not mark an order paid or deduct stock."""
        self.client.get(reverse("checkout_cancel"))

        self.order.refresh_from_db()
        self.product.refresh_from_db()

        self.assertEqual(
            self.order.status,
            Order.Status.PENDING,
        )
        self.assertEqual(self.product.stock, 5)


class CheckoutSuccessTests(TestCase):
    """Test shopping bag handling after returning from Stripe."""

    def setUp(self):
        """Create a product, order and matching checkout session."""
        category = Category.objects.create(
            name="Kites",
            slug="success-test-kites",
        )

        self.product = Product.objects.create(
            category=category,
            sku="SUCCESS-KITE-001",
            name="Success Test Kite",
            description="Test product",
            price=Decimal("250.00"),
            stock=5,
        )

        self.order = Order.objects.create(
            order_number="SUCCESS-TEST-001",
            full_name="Test Customer",
            email="customer@example.com",
            address_line_1="10 Test Street",
            city="Manchester",
            postcode="M1 1AA",
            order_total=Decimal("250.00"),
            delivery_cost=Decimal("0.00"),
            grand_total=Decimal("250.00"),
            stripe_session_id="cs_test_success_001",
        )

        OrderItem.objects.create(
            order=self.order,
            product=self.product,
            product_name=self.product.name,
            quantity=1,
            price=self.product.price,
        )

        self.bag = {str(self.product.pk): 1}

        session = self.client.session
        session["bag"] = self.bag.copy()
        session["checkout_order_id"] = self.order.pk
        session["checkout_bag"] = self.bag.copy()
        session.save()

    def get_success_page(self):
        """Return from Stripe with the Checkout Session ID."""
        return self.client.get(
            reverse("checkout_success"),
            {"session_id": self.order.stripe_session_id},
        )

    def test_paid_order_clears_bag(self):
        """A confirmed payment clears the matching shopping bag."""
        self.order.status = Order.Status.PAID
        self.order.save(update_fields=["status"])

        response = self.get_success_page()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.client.session.get("bag", {}), {})

    def test_pending_order_preserves_bag(self):
        """An unconfirmed payment must not clear the shopping bag."""
        response = self.get_success_page()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.client.session["bag"], self.bag)

    def test_stock_issue_preserves_bag(self):
        """An order with insufficient stock must not clear the bag."""
        self.order.status = Order.Status.STOCK_ISSUE
        self.order.save(update_fields=["status"])

        response = self.get_success_page()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.client.session["bag"], self.bag)

    def test_unrelated_order_does_not_clear_bag(self):
        """A Stripe Session ID alone cannot authorize bag clearing."""
        session = self.client.session
        session["checkout_order_id"] = 999999
        session.save()

        response = self.get_success_page()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.client.session["bag"], self.bag)

    def test_missing_session_id_preserves_bag(self):
        """A direct visit to the success page must not clear the bag."""
        self.order.status = Order.Status.PAID
        self.order.save(update_fields=["status"])

        response = self.client.get(reverse("checkout_success"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.client.session["bag"], self.bag)

    def test_changed_bag_is_not_cleared(self):
        """Items added after checkout must remain in the shopping bag."""
        self.order.status = Order.Status.PAID
        self.order.save(update_fields=["status"])

        changed_bag = {str(self.product.pk): 2}

        session = self.client.session
        session["bag"] = changed_bag
        session.save()

        response = self.get_success_page()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.client.session["bag"], changed_bag)

    def test_paid_order_displays_order_number(self):
        """Display the order number after confirmed payment."""
        self.order.status = Order.Status.PAID
        self.order.save(update_fields=["status"])

        response = self.get_success_page()

        self.assertContains(response, self.order.order_number)

    def test_pending_order_displays_refresh_script(self):
        """Load the refresh script while payment is pending."""
        response = self.get_success_page()

        self.assertContains(response, "js/checkout-success.js")

    def test_paid_order_remains_confirmed_after_refresh(self):
        """A paid order remains confirmed when the page is refreshed."""
        self.order.status = Order.Status.PAID
        self.order.save(update_fields=["status"])

        self.get_success_page()
        response = self.get_success_page()

        self.assertContains(response, "Thank you for your order!")
        self.assertContains(response, self.order.order_number)
        self.assertEqual(self.client.session.get("bag", {}), {})

    def test_paid_order_does_not_load_refresh_script(self):
        """Do not load the refresh script after confirmed payment."""
        self.order.status = Order.Status.PAID
        self.order.save(update_fields=["status"])

        response = self.get_success_page()

        self.assertNotContains(response, "js/checkout-success.js")


@override_settings(
    EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
)
class OrderConfirmationEmailTests(TestCase):
    """Test order confirmation emails after verified Stripe payments."""

    def setUp(self):
        """Create a pending order with one product."""
        category = Category.objects.create(
            name="Kites",
            slug="email-test-kites",
        )

        self.product = Product.objects.create(
            category=category,
            sku="EMAIL-KITE-001",
            name="Email Test Kite",
            description="Test product",
            price=Decimal("250.00"),
            stock=5,
        )

        self.order = Order.objects.create(
            order_number="EMAIL-TEST-001",
            full_name="Test Customer",
            email="customer@example.com",
            address_line_1="10 Test Street",
            city="Manchester",
            postcode="M1 1AA",
            order_total=Decimal("250.00"),
            delivery_cost=Decimal("0.00"),
            grand_total=Decimal("250.00"),
            stripe_session_id="cs_test_email_001",
        )

        OrderItem.objects.create(
            order=self.order,
            product=self.product,
            product_name=self.product.name,
            quantity=1,
            price=self.product.price,
        )

        self.event = {
            "type": "checkout.session.completed",
            "data": {
                "object": {
                    "id": self.order.stripe_session_id,
                    "payment_status": "paid",
                    "currency": "gbp",
                    "amount_total": 25000,
                },
            },
        }

    def send_webhook(self):
        """Send a mocked, verified Stripe webhook event."""
        with patch(
            "checkout.webhooks.stripe.Webhook.construct_event",
            return_value=self.event,
        ):
            return self.client.post(
                reverse("stripe_webhook"),
                data="{}",
                content_type="application/json",
                HTTP_STRIPE_SIGNATURE="test_signature",
            )

    def test_paid_order_sends_confirmation_email(self):
        """A verified payment sends one email with order details."""
        with self.captureOnCommitCallbacks(execute=True):
            response = self.send_webhook()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(mail.outbox), 1)

        email = mail.outbox[0]

        self.assertEqual(email.to, ["customer@example.com"])
        self.assertIn(self.order.order_number, email.subject)
        self.assertIn("Email Test Kite", email.body)
        self.assertIn("250.00", email.body)

    def test_duplicate_webhook_does_not_resend_email(self):
        """Repeated payment confirmation does not send another email."""
        with self.captureOnCommitCallbacks(execute=True):
            self.send_webhook()

        with self.captureOnCommitCallbacks(execute=True):
            response = self.send_webhook()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(mail.outbox), 1)

    def test_stock_issue_does_not_send_confirmation_email(self):
        """Insufficient stock prevents normal order confirmation."""
        self.product.stock = 0
        self.product.save(update_fields=["stock"])

        with self.captureOnCommitCallbacks(execute=True):
            response = self.send_webhook()

        self.order.refresh_from_db()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            self.order.status,
            Order.Status.STOCK_ISSUE,
        )
        self.assertEqual(len(mail.outbox), 0)

    @patch(
        "checkout.emails.send_mail",
        side_effect=Exception("Email service unavailable"),
    )
    def test_email_failure_does_not_rollback_paid_order(self, mocked_send):
        """Email failures do not undo confirmed payments or stock changes."""
        with self.captureOnCommitCallbacks(execute=True):
            response = self.send_webhook()

        self.order.refresh_from_db()
        self.product.refresh_from_db()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.order.status, Order.Status.PAID)
        self.assertEqual(self.product.stock, 4)
        mocked_send.assert_called_once()
