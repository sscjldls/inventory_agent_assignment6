from django.test import TestCase
from django.urls import reverse

from .models import Item


class ChatSmokeTests(TestCase):
    def test_chat_page_loads(self):
        response = self.client.get(reverse("chat"))
        self.assertEqual(response.status_code, 200)

    def test_item_can_be_saved(self):
        item = Item.objects.create(name="widget", quantity=3, price="2.50")
        self.assertEqual(Item.objects.get(pk=item.pk).quantity, 3)
