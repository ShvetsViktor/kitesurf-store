from django.test import TestCase
from django.urls import reverse


class OrderHistoryTests(TestCase):
    """Test customer order history functionality."""

    def test_order_history_requires_login(self):
        """Verify anonymous users are redirected to login."""
        url = reverse("order_history")

        response = self.client.get(url)

        self.assertRedirects(
            response,
            f"{reverse('account_login')}?next={url}",
        )
