from django.test import TestCase
from django.urls import reverse


class DjangoServiceTests(TestCase):
    def test_root_endpoint_returns_expected_payload(self):
        response = self.client.get(reverse("root"))

        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, '{"Hello": "World"}')

    def test_items_endpoint_returns_empty_list(self):
        response = self.client.get(reverse("item-list"))

        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, "[]")

    def test_metrics_endpoint_is_served(self):
        response = self.client.get(reverse("metrics"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "text/plain")
        self.assertIn("requests_total", response.content.decode())
