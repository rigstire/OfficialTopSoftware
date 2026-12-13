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
            ("Ethan Negus", "East Coast Regional Director"),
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
                "team/ethan-negus.jpg",
                "team/devin.jpg",
                "team/logan.jpg",
            ],
        )
        for path in photos:
            with self.subTest(photo=path):
                self.assertIsNotNone(finders.find(path), "%s is missing from home/static" % path)
        self.assertEqual(body.count('class="about-team-initials"'), 0)

    def test_policy_pages_have_business_details(self):
        privacy = self.client.get(reverse("privacy")).content.decode()
        terms = self.client.get(reverse("terms")).content.decode()
        for body in (privacy, terms):
            self.assertIn("Parte LLC, doing business as TopSoftware", body)
            self.assertIn("Last updated December 7, 2026", body)
            self.assertNotRegex(body, r"\[[A-Z ]+\]")
        self.assertIn("1702 E Behrend Drive, Phoenix, AZ", privacy)
        self.assertIn("State of Arizona", terms)


class RobotsPageTests(TestCase):
    def test_robots_page_loads_with_call_and_email(self):
        body = self.client.get(reverse("robots_page")).content.decode()
        self.assertIn("TopSoftware Robots", body)
        self.assertIn('href="tel:7608011172"', body)
        self.assertIn("mailto:isaacchaidez@topsoftware.tech", body)
        self.assertNotIn("<form", body)

    def test_robots_txt_still_served(self):
        self.assertEqual(self.client.get(reverse("robots")).status_code, 200)

    def test_sitemap_lists_robots_page(self):
        self.assertIn("/robots/", self.client.get(reverse("sitemap")).content.decode())

    def test_robots_page_keeps_draft_prices_and_independence_line(self):
        body = self.client.get(reverse("robots_page")).content.decode()
        for price in ("$10,900", "$20,400", "$4,490", "From $19,900", "From $349", "$749",
                      "$549", "$1,499", "$699", "$1,849", "$849", "$399", "$199"):
            self.assertIn(price, body)
        self.assertIn("is not affiliated with Unitree", body)
        self.assertNotIn("import paperwork", body)
        self.assertIn("at least 1 meter", body)
        self.assertIn(reverse("robots_order_robot", args=["g1"]), body)
        self.assertNotIn("4,990", body)
        self.assertEqual(body.count("Buy from <strong class=\"rb-grad\">$4,490</strong>"), 1)

    def test_robots_page_has_schools_price(self):
        body = self.client.get(reverse("robots_page")).content.decode()
        self.assertIn("Schools &amp; colleges", body)
        self.assertIn("Unitree R1 EDU for classrooms", body)
        self.assertEqual(body.count("From $16,900"), 1)
        self.assertIn("Formal written quote within one business day", body)
        low = body.lower()
        # Not offered: purchase orders, net terms, tax forms, lesson plans, grants.
        for banned in ("purchase order", "net-30", "net 30", "w-9", "lesson", "curriculum", "grant"):
            self.assertNotIn(banned, low)

    def test_robots_page_is_live_safe(self):
        body = self.client.get(reverse("robots_page")).content.decode()
        low = body.lower()
        # No payment or stock promises, rentals and monthly plans by request only.
        for banned in ("deposit", "in stock", "ships today", "demo mode", "js.stripe.com", "card number"):
            self.assertNotIn(banned, low)
        self.assertIn("by request", low)
        self.assertIn("No payment to reserve", body)
        self.assertIn("within one business day", body)
        self.assertIn("confirmed when you reserve", body)
        # Every picture is either a credited Creative Commons photo or a labelled drawing of ours.
        self.assertNotIn("yt-", body)
        self.assertNotIn("i.ytimg.com", body)
        self.assertIn("creativecommons.org/licenses/by/4.0", body)
        self.assertIn("creativecommons.org/licenses/by-sa/2.0", body)
        self.assertIn("RuinDig/Yuki Uchida", body)
        self.assertIn("Illustration, not a photo", body)

    def test_robot_images_on_disk_are_only_the_licensed_ones(self):
        from pathlib import Path
        folder = Path(__file__).resolve().parent / "static" / "robots"
        self.assertEqual(sorted(p.name for p in folder.glob("*.webp")), ["g1-stage.webp", "go2-street.webp"])

    def test_reserve_links_redirect_to_reserve_request_page(self):
        from home.robots_catalog import RESERVE_URL
        r = self.client.get(reverse("robots_order_robot", args=["go2-pro"]) + "?plan=rent")
        self.assertEqual(r.status_code, 302)
        self.assertEqual(r["Location"], RESERVE_URL + "?robot=go2-pro&plan=rent")
        r = self.client.get(reverse("robots_order") + "?plan=steal")
        self.assertEqual(r["Location"], RESERVE_URL)
        self.assertEqual(self.client.post(reverse("robots_order"), {"name": "x"}).status_code, 302)

    def test_films_send_a_referrer_and_always_link_to_youtube(self):
        """The site sends Referrer-Policy: same-origin; without its own policy the YouTube player shows Error 153."""
        from pathlib import Path
        js = (Path(__file__).resolve().parent / "static" / "robots" / "robots.js").read_text()
        self.assertIn("strict-origin-when-cross-origin", js)
        self.assertLess(js.index("referrerpolicy"), js.index("f.src ="))
        body = self.client.get(reverse("robots_page")).content.decode()
        for vid in ("v1Q4Su54iho", "GzX1qOIO1bE", "6zPvT0ig1VM"):
            self.assertEqual(body.count('href="https://www.youtube.com/watch?v=%s"' % vid), 2)

    def test_compare_has_phone_cards_for_all_four(self):
        body = self.client.get(reverse("robots_page")).content.decode()
        self.assertEqual(body.count('class="rb-cmp-card"'), 4)
        self.assertNotIn("Swipe the table", body)

