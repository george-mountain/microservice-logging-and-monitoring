from django.test import TestCase
from rest_framework.test import APIClient

from .models import Item


class ItemAPITests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_create_item_success(self):
        payload = {"name": "Widget", "description": "A useful item"}

        response = self.client.post("/api/items/", payload, format="json")

        self.assertEqual(response.status_code, 201)
        self.assertEqual(Item.objects.count(), 1)
        item = Item.objects.get()
        self.assertEqual(item.name, "Widget")
        self.assertEqual(item.description, "A useful item")

    def test_create_item_invalid_payload_returns_400(self):
        payload = {"name": "Widget"}

        response = self.client.post("/api/items/", payload, format="json")

        self.assertEqual(response.status_code, 400)
        self.assertEqual(Item.objects.count(), 0)
        self.assertIn("description", response.data)

    def test_get_missing_item_returns_404(self):
        response = self.client.get("/api/items/999/")

        self.assertEqual(response.status_code, 404)
