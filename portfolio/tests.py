import re

from django.contrib.staticfiles import finders
from django.test import TestCase
from django.urls import reverse

from .views import MEDIA_SECTIONS


class MediaPortfolioTests(TestCase):
    def setUp(self):
        self.response = self.client.get(reverse("media_portfolio"))
        self.body = self.response.content.decode()

    def test_page_loads_at_portfolio_media(self):
        self.assertEqual(reverse("media_portfolio"), "/portfolio/media")
        self.assertEqual(self.response.status_code, 200)

    def test_every_card_is_shown(self):
        for section in MEDIA_SECTIONS:
            for card in section["cards"]:
                self.assertIn(card["title"], self.body)

    def test_every_photo_and_video_file_exists(self):
        paths = re.findall(r'(?:src|poster)="/static/(media/[^"]+)"', self.body)
        self.assertGreaterEqual(len(paths), 15)
        for path in paths:
            with self.subTest(file=path):
                self.assertIsNotNone(finders.find(path), f"missing static file: {path}")

    def test_contact_details_and_button(self):
        self.assertIn("(760) 801-1172", self.body)
        self.assertIn("isaacchaidez@topsoftware.tech", self.body)
        self.assertIn("Ask about a shoot", self.body)
        self.assertIn(f'href="{reverse("contact")}"', self.body)

    def test_linked_from_menu_footer_and_sitemap(self):
        home = self.client.get(reverse("home")).content.decode()
        self.assertGreaterEqual(home.count('href="/portfolio/media"'), 3)
        self.assertIn("/portfolio/media", self.client.get(reverse("sitemap")).content.decode())
