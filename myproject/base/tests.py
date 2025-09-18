from rest_framework.test import APITestCase
from django.urls import reverse
from base.models import Item

class ItemListViewTests(APITestCase):
    def setUp(self):
        Item.objects.create(name="Test Item 1")
        Item.objects.create(name="Test Item 2")

    def test_list_items(self):
        url = reverse('item-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 2)

