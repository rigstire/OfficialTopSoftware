import re

from django.contrib.staticfiles import finders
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
        team = (
            ("Isaac Chaidez", "President &amp; Co-Owner"),
            ("Nick Brodsky", "President &amp; Co-Owner"),
            ("Ethan Robison", "Vice President"),
            ("Christopher", "President of Sales"),
            ("Ethan Negus", "East Coast Regional Recruiter"),
            ("Devin", "Developer"),
            ("Logan", "Developer"),
        )
        position = -1
        for name, role in team:
            marker = '<h3 class="about-team-name">%s</h3>' % name
            self.assertIn(marker, body)
            self.assertGreater(body.index(marker), position)
            position = body.index(marker)
            self.assertIn('<p class="about-team-role">%s</p>' % role, body[position:])
        self.assertEqual(body.count('class="about-team-member"'), len(team))
        self.assertNotIn("Stomma", body)

    def test_about_team_photos_exist(self):
        body = self.client.get(reverse("about")).content.decode()
        photos = re.findall(r'class="about-team-photo" src="/static/(team/[^"]+)"', body)
        self.assertEqual(
            photos,
            [
                "team/isaac-chaidez.jpg",
                "team/nick-brodsky.jpg",
                "team/ethan-robison.jpg",
                "team/christopher.jpg",
                "team/devin.jpg",
                "team/logan.jpg",
            ],
        )
        for path in photos:
            with self.subTest(photo=path):
                self.assertIsNotNone(finders.find(path), "%s is missing from home/static" % path)
        # Ethan Negus has no photo yet, so he keeps an initials circle.
        self.assertEqual(body.count('class="about-team-initials"'), 1)

    def test_policy_pages_have_business_details(self):
        privacy = self.client.get(reverse("privacy")).content.decode()
        terms = self.client.get(reverse("terms")).content.decode()
        for body in (privacy, terms):
            self.assertIn("Parte LLC, doing business as TopSoftware", body)
            self.assertIn("Last updated December 7, 2026", body)
            self.assertNotRegex(body, r"\[[A-Z ]+\]")
        self.assertIn("1702 E Behrend Drive, Phoenix, AZ", privacy)
        self.assertIn("State of Arizona", terms)
