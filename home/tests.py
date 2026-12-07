from django.test import TestCase
from django.urls import reverse

from .views import SITEMAP_URL_NAMES


class PublicPagesTests(TestCase):
    def test_every_sitemap_page_loads(self):
        for name in SITEMAP_URL_NAMES:
            with self.subTest(page=name):
                self.assertEqual(self.client.get(reverse(name)).status_code, 200)

    def test_sitemap_lists_privacy_and_terms(self):
        body = self.client.get(reverse("sitemap")).content.decode()
        self.assertIn("/privacy/", body)
        self.assertIn("/terms/", body)

    def test_footer_links_to_privacy_and_terms(self):
        for name in SITEMAP_URL_NAMES:
            with self.subTest(page=name):
                body = self.client.get(reverse(name)).content.decode()
                self.assertIn('href="/privacy/"', body)
                self.assertIn('href="/terms/"', body)

    def test_about_shows_team(self):
        body = self.client.get(reverse("about")).content.decode()
        for text in (
            "Isaac Chaidez",
            "President &amp; Co-Owner",
            "Nick Brodsky",
            "Christopher",
            "President of Sales",
            "Ethan Negus",
            "East Coast Regional Recruiter",
        ):
            self.assertIn(text, body)
        self.assertNotIn("Stomma", body)

    def test_policy_pages_have_business_details(self):
        privacy = self.client.get(reverse("privacy")).content.decode()
        terms = self.client.get(reverse("terms")).content.decode()
        for body in (privacy, terms):
            self.assertIn("Parte LLC, doing business as TopSoftware", body)
            self.assertIn("Last updated December 7, 2026", body)
            self.assertNotRegex(body, r"\[[A-Z ]+\]")
        self.assertIn("1702 E Behrend Drive, Phoenix, AZ", privacy)
        self.assertIn("State of Arizona", terms)
