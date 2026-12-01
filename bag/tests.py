from decimal import Decimal

from django.test import TestCase
from django.urls import reverse

from products.models import Category, Product, ProductImage
from .utils import get_bag_details


class ShoppingBagTests(TestCase):
    """Test session-based shopping bag functionality."""
    def setUp(self):
        self.category = Category.objects.create(
            name="Kites",
            slug="kites",
        )

        self.active_product = Product.objects.create(
            category=self.category,
            sku="KITE-001",
            name="Active Kite",
            description="Test description",
            price=Decimal("500.00"),
            stock=5,
            is_active=True,
        )

        self.inactive_product = Product.objects.create(
            category=self.category,
            sku="KITE-002",
            name="Inactive Kite",
            description="Test description",
            price=Decimal("600.00"),
            stock=5,
            is_active=False,
        )

        self.out_of_stock_product = Product.objects.create(
            category=self.category,
            sku="KITE-003",
            name="Out of Stock Kite",
            description="Test description",
            price=Decimal("700.00"),
            stock=0,
            is_active=True,
        )

    def test_add_available_product_to_empty_bag(self):
        """Verify adding an available product to an empty session bag."""
        response = self.client.post(
            reverse(
                "bag_add",
                args=[self.active_product.pk],
            )
        )

        session = self.client.session
        bag = session.get("bag")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(bag, {str(self.active_product.pk): 1})

    def test_adding_same_product_increases_quantity(self):
        """Verify adding the same product twice increases its quantity."""
        self.client.post(
            reverse(
                "bag_add",
                args=[self.active_product.pk],
            )
        )

        self.client.post(
            reverse(
                "bag_add",
                args=[self.active_product.pk],
            )
        )

        session = self.client.session
        bag = session.get("bag")

        self.assertEqual(bag[str(self.active_product.pk)], 2)

    def test_cannot_add_nonexistent_product(self):
        """Verify nonexistent products cannot be added to the bag."""
        response = self.client.post(
            reverse(
                "bag_add",
                args=[999999],
            )
        )

        bag = self.client.session.get("bag", {})

        self.assertEqual(response.status_code, 404)
        self.assertNotIn("999999", bag)

    def test_update_product_quantity(self):
        """Verify an existing bag item's quantity can be updated."""
        self.client.post(
            reverse("bag_add", args=[self.active_product.pk])
        )
        self.client.post(
            reverse("bag_update", args=[self.active_product.pk]),
            {"quantity": 3}
        )
        bag = self.client.session.get("bag", {})

        self.assertEqual(
            bag[str(self.active_product.pk)],
            3
        )

    def test_removing_product_preserves_other_bag_items(self):
        """Verify removing one product does not affect other bag items."""
        active_product_second = Product.objects.create(
            category=self.category,
            sku="KITE-004",
            name="Hectic Kite",
            description="Test description",
            price=Decimal("500.00"),
            stock=5,
            is_active=True,
        )

        self.client.post(
            reverse("bag_add", args=[self.active_product.pk])
        )
        self.client.post(
            reverse("bag_add", args=[active_product_second.pk])
        )
        self.client.post(
            reverse("bag_remove", args=[self.active_product.pk])
        )
        bag = self.client.session.get("bag", {})

        self.assertIn(str(active_product_second.pk), bag)
        self.assertNotIn(str(self.active_product.pk), bag)
        self.assertEqual(bag[str(active_product_second.pk)], 1)

    def test_bag_calculates_item_subtotal(self):
        """Verify item subtotal equals product price multiplied by quantity."""
        self.client.post(
            reverse("bag_add", args=[self.active_product.pk])
        )
        self.client.post(
            reverse("bag_add", args=[self.active_product.pk])
        )
        bag = self.client.session.get("bag", {})
        details = get_bag_details(bag)
        item = details["items"][0]

        self.assertEqual(
            item["subtotal"],
            self.active_product.price * 2,
        )

    def test_bag_calculates_grand_total(self):
        """Verify bag total equals the sum of all item subtotals."""
        active_product_second = Product.objects.create(
            category=self.category,
            sku="KITE-005",
            name="Hectic Kite",
            description="Test description",
            price=Decimal("500.00"),
            stock=5,
            is_active=True,
        )
        self.client.post(
            reverse("bag_add", args=[self.active_product.pk])
        )
        self.client.post(
            reverse("bag_add", args=[self.active_product.pk])
        )
        self.client.post(
            reverse("bag_add", args=[active_product_second.pk])
        )
        bag = self.client.session.get("bag", {})
        details = get_bag_details(bag)
        total = details["total"]
        expected_total = (self.active_product.price * 2
                          + active_product_second.price)

        self.assertEqual(
            total,
            expected_total
        )

    def test_cannot_add_inactive_product_to_bag(self):
        """Verify inactive products cannot be added to the shopping bag."""
        response = self.client.post(
            reverse("bag_add", args=[self.inactive_product.pk])
        )
        bag = self.client.session.get("bag", {})

        self.assertNotIn(str(self.inactive_product.pk), bag)
        self.assertEqual(response.status_code, 404)

    def test_cannot_add_out_of_stock_product_to_bag(self):
        """Verify out-of-stock products cannot be added to the bag."""
        response = self.client.post(
            reverse("bag_add", args=[self.out_of_stock_product.pk])
        )
        bag = self.client.session.get("bag", {})

        self.assertNotIn(str(self.out_of_stock_product.pk), bag)
        self.assertEqual(response.status_code, 404)

    def test_cannot_add_more_than_available_stock(self):
        """Verify bag quantity cannot exceed available product stock."""
        self.client.post(
            reverse("bag_add", args=[self.active_product.pk])
        )
        self.client.post(
            reverse("bag_add", args=[self.active_product.pk])
        )
        self.client.post(
            reverse("bag_add", args=[self.active_product.pk])
        )
        self.client.post(
            reverse("bag_add", args=[self.active_product.pk])
        )
        self.client.post(
            reverse("bag_add", args=[self.active_product.pk])
        )
        self.client.post(
            reverse("bag_add", args=[self.active_product.pk])
        )
        bag = self.client.session.get("bag", {})

        self.assertEqual(
            bag[str(self.active_product.pk)],
            self.active_product.stock
        )

    def test_cannot_update_nonexistent_product(self):
        """Verify nonexistent products cannot be updated in the bag."""
        response = self.client.post(
            reverse("bag_update", args=[999999]),
            {"quantity": 1}
        )
        bag = self.client.session.get("bag", {})

        self.assertNotIn("999999", bag)
        self.assertEqual(response.status_code, 404)

    def test_cannot_update_inactive_product(self):
        """Verify inactive products cannot be updated in the bag."""
        response = self.client.post(
            reverse("bag_update", args=[self.inactive_product.pk]),
            {"quantity": 3}
        )
        bag = self.client.session.get("bag", {})

        self.assertEqual(response.status_code, 404)
        self.assertNotIn(str(self.inactive_product.pk), bag)

    def test_cannot_update_out_of_stock_product(self):
        """Verify out of stock products cannot be updated in the bag."""
        response = self.client.post(
            reverse("bag_update", args=[self.out_of_stock_product.pk]),
            {"quantity": 3}
        )
        bag = self.client.session.get("bag", {})

        self.assertEqual(response.status_code, 404)
        self.assertNotIn(str(self.out_of_stock_product.pk), bag)

    def test_cannot_update_zero_or_negative_quantity(self):
        """Verify zero and negative quantities are rejected."""
        self.client.post(
            reverse("bag_add", args=[self.active_product.pk])
        )
        for quantity in (0, -2):
            with self.subTest(quantity=quantity):
                self.client.post(
                    reverse("bag_update", args=[self.active_product.pk]),
                    {"quantity": quantity}
                )
                bag = self.client.session.get("bag", {})

                self.assertEqual(bag[str(self.active_product.pk)], 1)

    def test_cannot_update_non_numeric_or_missing_quantity(self):
        """Verify invalid quantity input
        is rejected without changing the bag."""
        self.client.post(
            reverse("bag_add", args=[self.active_product.pk])
        )

        for data in ({"quantity": "abc"}, {}):
            with self.subTest(data=data):
                response = self.client.post(
                    reverse("bag_update", args=[self.active_product.pk]),
                    data
                )

                bag = self.client.session.get("bag", {})

                self.assertEqual(response.status_code, 400)
                self.assertEqual(bag[str(self.active_product.pk)], 1)

    def test_cannot_update_quantity_above_stock(self):
        """Verify bag quantity cannot be updated above available stock."""
        self.client.post(
            reverse("bag_add", args=[self.active_product.pk])
        )
        self.client.post(
            reverse("bag_update", args=[self.active_product.pk]),
            {"quantity": 10}
        )
        bag = self.client.session.get("bag", {})

        self.assertEqual(
            bag[str(self.active_product.pk)],
            1
        )

    def test_cannot_update_product_not_in_bag(self):
        response = self.client.post(
            reverse("bag_update", args=[self.active_product.pk]),
            {"quantity": 3}
        )
        bag = self.client.session.get("bag", {})

        self.assertNotIn(
            str(self.active_product.pk),
            bag
        )
        self.assertEqual(response.status_code, 404)

    def test_empty_bag_returns_no_items_and_zero_total(self):
        """Verify an empty bag contains no items and has a zero total."""
        bag_details = get_bag_details({})
        self.assertEqual(bag_details, {'items': [], 'total': Decimal('0.00')})

    def test_bag_detail_page_returns_200(self):
        """Verify the shopping bag page returns HTTP 200."""
        response = self.client.get(reverse("bag_detail"))

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "bag/bag_detail.html")

    def test_bag_detail_context_contains_items_and_total(self):
        """Verify the bag page context contains items and the grand total."""
        self.client.post(
            reverse("bag_add", args=[self.active_product.pk])
        )
        response = self.client.get(reverse("bag_detail"))

        self.assertEqual(len(response.context["items"]), 1)
        self.assertEqual(response.context["total"], Decimal("500.00"))

    def test_bag_detail_displays_item_details(self):
        """Verify the bag page displays product name,
        price, quantity and subtotal."""
        self.client.post(
            reverse("bag_add", args=[self.active_product.pk])
        )
        self.client.post(
            reverse("bag_update", args=[self.active_product.pk]),
            {"quantity": 3},
        )

        response = self.client.get(reverse("bag_detail"))

        self.assertContains(response, self.active_product.name)
        self.assertContains(response, "500.00")
        self.assertContains(response, "3")
        self.assertContains(response, "1500.00")

    def test_bag_detail_displays_total(self):
        """Verify the bag page displays the overall shopping bag total."""
        self.client.post(
            reverse("bag_add", args=[self.active_product.pk])
        )
        self.client.post(
            reverse("bag_update", args=[self.active_product.pk]),
            {"quantity": 3}
        )
        response = self.client.get(reverse("bag_detail"))

        self.assertContains(
            response,
            '<span id="bag-total">1500.00</span>',
            html=True,
        )

    def test_bag_detail_displays_product_image(self):
        """Verify the bag page displays the product image."""
        image = ProductImage.objects.create(
            product=self.active_product,
            image="products/test-kite.webp",
            is_primary=True,
        )
        self.client.post(
            reverse("bag_add", args=[self.active_product.pk])
        )
        response = self.client.get(reverse("bag_detail"))
        self.assertContains(
            response, image.image.url
        )

    def test_bag_detail_displays_fallback_image(self):
        """Verify the bag page displays
        a fallback when no product image exists."""
        self.client.post(
            reverse("bag_add", args=[self.active_product.pk])
        )
        response = self.client.get(reverse("bag_detail"))
        self.assertContains(
            response, "/static/images/default-image-fallback.webp"
        )

    def test_bag_detail_uses_first_image_when_no_primary_exists(self):
        """Verify the bag displays an image when none is marked primary."""
        image = ProductImage.objects.create(
            product=self.active_product,
            image="products/test-kite.webp",
            is_primary=False,
        )
        self.client.post(
            reverse("bag_add", args=[self.active_product.pk])
        )
        response = self.client.get(reverse("bag_detail"))
        self.assertContains(
            response, image.image.url
        )

    def test_out_of_stock_product_has_no_add_to_bag_form(self):
        """Verify out-of-stock products cannot be added from the PDP."""
        response = self.client.get(
            reverse("product_detail", args=[self.out_of_stock_product.pk])
        )
        url = reverse(
            "bag_add",
            args=[self.out_of_stock_product.pk]
        )
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, f'action="{url}"')

    def test_add_product_returns_json_response(self):
        """Verify adding a product returns JSON with updated quantity."""
        response = self.client.post(
            reverse("bag_add", args=[self.active_product.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "application/json")

        data = response.json()

        self.assertTrue(data["success"])
        self.assertEqual(data["quantity"], 1)
        self.assertEqual(data["bag_count"], 1)

        self.assertEqual(
            self.client.session["bag"],
            {str(self.active_product.pk): 1},
        )

    def test_add_product_rejects_stock_limit(self):
        """Verify adding beyond stock returns an error."""
        session = self.client.session
        session["bag"] = {
            str(self.active_product.pk): self.active_product.stock
        }
        session.save()

        response = self.client.post(
            reverse("bag_add", args=[self.active_product.pk])
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            self.client.session["bag"][str(self.active_product.pk)],
            self.active_product.stock,
        )

    def test_update_product_returns_json_response(self):
        """Verify updating quantity returns the new quantity."""
        session = self.client.session
        session["bag"] = {str(self.active_product.pk): 1}
        session.save()

        response = self.client.post(
            reverse("bag_update", args=[self.active_product.pk]),
            {"quantity": 3},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["quantity"], 3)
        self.assertEqual(response.json()["bag_count"], 3)

    def test_update_rejects_quantity_exceeding_stock(self):
        """Verify quantity cannot exceed available stock."""
        session = self.client.session
        session["bag"] = {str(self.active_product.pk): 1}
        session.save()

        response = self.client.post(
            reverse("bag_update", args=[self.active_product.pk]),
            {"quantity": self.active_product.stock + 1},
        )

        self.assertEqual(response.status_code, 400)
        self.assertEqual(
            self.client.session["bag"][str(self.active_product.pk)],
            1,
        )

    def test_update_rejects_zero_quantity(self):
        """Verify zero quantity is rejected."""
        session = self.client.session
        session["bag"] = {str(self.active_product.pk): 1}
        session.save()

        response = self.client.post(
            reverse("bag_update", args=[self.active_product.pk]),
            {"quantity": 0},
        )

        self.assertEqual(response.status_code, 400)

    def test_update_rejects_negative_quantity(self):
        """Verify negative quantity is rejected."""
        session = self.client.session
        session["bag"] = {str(self.active_product.pk): 1}
        session.save()

        response = self.client.post(
            reverse("bag_update", args=[self.active_product.pk]),
            {"quantity": -1},
        )

        self.assertEqual(response.status_code, 400)

    def test_update_invalid_quantity_returns_json_error(self):
        """Verify invalid quantity returns a JSON error."""
        session = self.client.session
        session["bag"] = {str(self.active_product.pk): 1}
        session.save()

        response = self.client.post(
            reverse("bag_update", args=[self.active_product.pk]),
            {"quantity": "abc"},
        )

        self.assertEqual(response.status_code, 400)
        self.assertFalse(response.json()["success"])

    def test_update_empty_quantity_returns_json_error(self):
        """Verify empty quantity returns a JSON error."""
        session = self.client.session
        session["bag"] = {str(self.active_product.pk): 1}
        session.save()

        response = self.client.post(
            reverse("bag_update", args=[self.active_product.pk]),
            {"quantity": ""},
        )

        self.assertEqual(response.status_code, 400)
        self.assertFalse(response.json()["success"])

    def test_remove_product_returns_json_response(self):
        """Verify removing a product returns a JSON response."""
        session = self.client.session
        session["bag"] = {str(self.active_product.pk): 1}
        session.save()

        response = self.client.post(
            reverse("bag_remove", args=[self.active_product.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()["success"])
        self.assertEqual(response.json()["bag_count"], 0)
        self.assertNotIn(
            str(self.active_product.pk),
            self.client.session["bag"],
        )

    def test_bag_add_rejects_get_request(self):
        """Verify adding products requires POST."""
        response = self.client.get(
            reverse("bag_add", args=[self.active_product.pk])
        )
        self.assertEqual(response.status_code, 405)

    def test_bag_update_rejects_get_request(self):
        """Verify updating quantities requires POST."""
        response = self.client.get(
            reverse("bag_update", args=[self.active_product.pk])
        )
        self.assertEqual(response.status_code, 405)

    def test_bag_remove_rejects_get_request(self):
        """Verify removing products requires POST."""
        response = self.client.get(
            reverse("bag_remove", args=[self.active_product.pk])
        )
        self.assertEqual(response.status_code, 405)

    def test_bag_page_displays_quantity_update_form(self):
        """Verify shopping bag displays a quantity update form."""
        session = self.client.session
        session["bag"] = {str(self.active_product.pk): 1}
        session.save()

        response = self.client.get(reverse("bag_detail"))

        self.assertContains(
            response,
            f'action="{reverse("bag_update", args=[self.active_product.pk])}"',
        )
        self.assertContains(response, 'name="quantity"')
        self.assertContains(response, 'method="post"')

    def test_bag_page_displays_remove_form(self):
        """Verify shopping bag displays a product removal form."""
        session = self.client.session
        session["bag"] = {str(self.active_product.pk): 1}
        session.save()

        response = self.client.get(reverse("bag_detail"))

        self.assertContains(
            response,
            f'action="{reverse("bag_remove", args=[self.active_product.pk])}"',
        )
        self.assertContains(response, "Remove")

    def test_empty_bag_displays_message(self):
        """Verify empty shopping bag displays a helpful message."""
        response = self.client.get(reverse("bag_detail"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Your shopping bag is empty.")

    def test_bag_page_displays_continue_shopping_link(self):
        """Verify shopping bag provides navigation to the catalogue."""
        response = self.client.get(reverse("bag_detail"))

        self.assertContains(
            response,
            f'href="{reverse("product_list")}"',
        )
        self.assertContains(response, "Continue Shopping")

    def test_update_returns_subtotal_and_total(self):
        """Verify quantity updates return recalculated bag totals."""
        session = self.client.session
        session["bag"] = {str(self.active_product.pk): 1}
        session.save()

        response = self.client.post(
            reverse("bag_update", args=[self.active_product.pk]),
            {"quantity": 3},
        )

        data = response.json()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(data["subtotal"], "1500.00")
        self.assertEqual(data["total"], "1500.00")

    def test_remove_returns_updated_total(self):
        """Verify removing a product returns the updated bag total."""
        session = self.client.session
        session["bag"] = {str(self.active_product.pk): 1}
        session.save()

        response = self.client.post(
            reverse("bag_remove", args=[self.active_product.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["total"], "0.00")

    def test_header_contains_shopping_bag_link(self):
        """Verify the shared header contains a link to the shopping bag."""
        response = self.client.get(reverse("home"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            f'href="{reverse("bag_detail")}"'
        )

    def test_checkout_link_hidden_for_empty_bag(self):
        """Verify checkout is hidden when the shopping bag is empty."""
        response = self.client.get(reverse("bag_detail"))

        self.assertEqual(response.status_code, 200)
        self.assertNotContains(
            response,
            f'href="{reverse("checkout")}"',
        )

    def test_checkout_link_visible_for_valid_bag(self):
        """Verify checkout is available when the bag contains valid items."""
        session = self.client.session
        session["bag"] = {str(self.active_product.pk): 1}
        session.save()

        response = self.client.get(reverse("bag_detail"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            f'href="{reverse("checkout")}"',
        )

    def test_checkout_link_hidden_for_unavailable_product(self):
        """Verify checkout is hidden when a product becomes unavailable."""
        session = self.client.session
        session["bag"] = {str(self.out_of_stock_product.pk): 1}
        session.save()

        response = self.client.get(reverse("bag_detail"))

        self.assertEqual(response.status_code, 200)
        self.assertNotContains(
            response,
            f'href="{reverse("checkout")}"',
        )


class ShoppingBagHeaderTests(TestCase):
    """Test shopping bag item count in the shared header."""

    def test_header_displays_zero_for_empty_bag(self):
        """Verify the header displays zero when the bag is empty."""
        response = self.client.get(reverse("home"))

        self.assertContains(
            response,
            '<span id="bag-count" '
            'class="badge rounded-pill bg-primary">0</span>',
            html=True,
        )

    def test_header_displays_total_quantity(self):
        """Verify the header counts all product quantities."""
        session = self.client.session
        session["bag"] = {
            "3": 2,
            "7": 1,
        }
        session.save()

        response = self.client.get(reverse("home"))

        self.assertContains(
            response,
            '<span id="bag-count" '
            'class="badge rounded-pill bg-primary">3</span>',
            html=True,
        )


class BagCheckoutValidationTests(TestCase):
    """Test shopping bag validation before checkout."""

    @classmethod
    def setUpTestData(cls):
        cls.category = Category.objects.create(
            name="Kites",
            slug="kites",
        )
        cls.product = Product.objects.create(
            category=cls.category,
            sku="CHECKOUT-KITE-001",
            name="Test Kite",
            description="Test product",
            price=Decimal("150.00"),
            stock=5,
            is_active=True,
        )

    def test_checkout_uses_current_product_price(self):
        """Calculate totals using the current database price."""
        self.product.price = Decimal("200.00")
        self.product.save()

        details = get_bag_details({str(self.product.pk): 2})

        self.assertEqual(details["total"], Decimal("400.00"))

    def test_checkout_rejects_insufficient_stock(self):
        """Reject quantities exceeding available stock."""
        with self.assertRaises(ValueError):
            get_bag_details({str(self.product.pk): 6})

    def test_checkout_rejects_inactive_product(self):
        """Reject products that are no longer active."""
        self.product.is_active = False
        self.product.save()

        with self.assertRaises(ValueError):
            get_bag_details({str(self.product.pk): 1})

    def test_checkout_rejects_missing_product(self):
        """Reject products that no longer exist."""
        with self.assertRaises(ValueError):
            get_bag_details({"999999": 1})

    def test_checkout_rejects_invalid_quantity(self):
        """Reject zero, negative and malformed quantities."""
        for quantity in (0, -1, "invalid"):
            with self.subTest(quantity=quantity):
                with self.assertRaises(ValueError):
                    get_bag_details({str(self.product.pk): quantity})


class BagUnavailableProductTests(TestCase):
    """Test handling of unavailable products in the shopping bag."""

    @classmethod
    def setUpTestData(cls):
        cls.category = Category.objects.create(
            name="Kites",
            slug="unavailable-kites",
        )
        cls.product = Product.objects.create(
            category=cls.category,
            sku="UNAVAILABLE-KITE-001",
            name="Test Kite",
            description="Test product",
            price=Decimal("150.00"),
            stock=5,
            is_active=True,
        )

    def test_bag_detail_handles_unavailable_product(self):
        """Display an error instead of HTTP 500."""
        session = self.client.session
        session["bag"] = {str(self.product.pk): 1}
        session.save()

        self.product.is_active = False
        self.product.save()

        response = self.client.get(reverse("bag_detail"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            "Some items in your bag are no longer available.",
        )

    def test_bag_update_handles_unavailable_other_product(self):
        """Reject updates when another bag item is unavailable."""
        other_product = Product.objects.create(
            category=self.category,
            sku="UNAVAILABLE-KITE-003",
            name="Other Kite",
            description="Another product",
            price=Decimal("100.00"),
            stock=2,
            is_active=True,
        )

        session = self.client.session
        session["bag"] = {
            str(self.product.pk): 1,
            str(other_product.pk): 1,
        }
        session.save()

        other_product.stock = 0
        other_product.save()

        response = self.client.post(
            reverse("bag_update", args=[self.product.pk]),
            {"quantity": 2},
        )

        self.assertEqual(response.status_code, 400)
        self.assertFalse(response.json()["success"])

        session = self.client.session
        self.assertEqual(session["bag"][str(self.product.pk)], 1)

    def test_bag_remove_handles_unavailable_remaining_product(self):
        """Allow removing an item even if another item is unavailable."""
        other_product = Product.objects.create(
            category=self.category,
            sku="UNAVAILABLE-KITE-002",
            name="Other Kite",
            description="Another product",
            price=Decimal("100.00"),
            stock=2,
            is_active=True,
        )

        session = self.client.session
        session["bag"] = {
            str(self.product.pk): 1,
            str(other_product.pk): 1,
        }
        session.save()

        self.product.is_active = False
        self.product.save()

        response = self.client.post(
            reverse("bag_remove", args=[other_product.pk]),
        )

        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()["success"])

    def test_unavailable_product_remains_visible_in_bag(self):
        """Allow customers to see and remove unavailable products."""
        session = self.client.session
        session["bag"] = {str(self.product.pk): 1}
        session.save()

        self.product.is_active = False
        self.product.save()

        response = self.client.get(reverse("bag_detail"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.product.name)
        self.assertContains(
            response,
            reverse("bag_remove", args=[self.product.pk]),
        )
        self.assertNotContains(response, "Your shopping bag is empty.")

    def test_unavailable_product_cannot_be_updated(self):
        """Hide quantity updates for unavailable products."""
        session = self.client.session
        session["bag"] = {str(self.product.pk): 1}
        session.save()

        self.product.stock = 0
        self.product.save()

        response = self.client.get(reverse("bag_detail"))

        self.assertContains(response, "Unavailable")
        self.assertNotContains(
            response,
            reverse("bag_update", args=[self.product.pk]),
        )

    def test_remove_unavailable_product_returns_valid_total(self):
        """Return a numeric total after removing an unavailable item."""
        session = self.client.session
        session["bag"] = {str(self.product.pk): 1}
        session.save()

        self.product.is_active = False
        self.product.save()

        response = self.client.post(
            reverse("bag_remove", args=[self.product.pk]),
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["total"], "0.00")
        self.assertEqual(response.json()["bag_count"], 0)

    def test_deleted_product_can_be_removed_from_bag(self):
        """Allow removing a product deleted from the database."""
        product_id = self.product.pk

        session = self.client.session
        session["bag"] = {str(product_id): 1}
        session.save()

        self.product.delete()

        response = self.client.get(reverse("bag_detail"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            reverse("bag_remove", args=[product_id]),
        )
        self.assertContains(response, "Unavailable")

        response = self.client.post(
            reverse("bag_remove", args=[product_id]),
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["total"], "0.00")
        self.assertEqual(response.json()["bag_count"], 0)
        self.assertEqual(self.client.session["bag"], {})
