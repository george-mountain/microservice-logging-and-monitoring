from django.test import TestCase
from rest_framework.test import APIClient

from .models import Item


class ItemApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_root_endpoint(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"Hello": "World"})

    def test_metrics_endpoint_returns_plain_text(self):
        response = self.client.get("/metrics/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("text/plain", response["Content-Type"])

    def test_item_list_empty(self):
        response = self.client.get("/api/items/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), [])

    def test_create_item(self):
        response = self.client.post(
            "/api/items/",
            {"name": "Widget", "description": "A useful item"},
            format="json",
        )
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()["name"], "Widget")
        self.assertTrue(Item.objects.filter(name="Widget").exists())

    def test_create_item_validation_error(self):
        response = self.client.post("/api/items/", {"name": "Widget"}, format="json")
        self.assertEqual(response.status_code, 400)
        self.assertIn("description", response.json())

    def test_item_detail_not_found(self):
        response = self.client.get("/api/items/999/")
        self.assertEqual(response.status_code, 404)

    def test_item_detail_update_and_delete(self):
        item = Item.objects.create(name="Widget", description="A useful item")

        update_response = self.client.put(
            f"/api/items/{item.pk}/",
            {"name": "Widget v2", "description": "Updated"},
            format="json",
        )
        self.assertEqual(update_response.status_code, 200)
        self.assertEqual(update_response.json()["name"], "Widget v2")

        delete_response = self.client.delete(f"/api/items/{item.pk}/")
        self.assertEqual(delete_response.status_code, 204)
        self.assertFalse(Item.objects.filter(pk=item.pk).exists())

    def test_item_detail_update_not_found(self):
        response = self.client.put(
            "/api/items/999/",
            {"name": "Widget v2", "description": "Updated"},
            format="json",
        )
        self.assertEqual(response.status_code, 404)
