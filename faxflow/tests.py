import sys
from django.test import TestCase, Client, override_settings
from django.urls import reverse
from django.core import mail
from .forms import FaxFlowTrialForm


@override_settings(EMAIL_BACKEND='django.core.mail.backends.locmem.EmailBackend')
class FaxFlowPageTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_faxflow_url_resolves(self):
        self.assertEqual(reverse('faxflow'), '/faxflow/')

    def test_trial_form_requires_fields(self):
        form = FaxFlowTrialForm({})
        self.assertFalse(form.is_valid())
        self.assertIn('name', form.errors)
        self.assertIn('practice_name', form.errors)
        self.assertIn('phone', form.errors)
        self.assertNotIn('email', form.errors)
        self.assertNotIn('notes', form.errors)

    def test_trial_form_post_valid(self):
        response = self.client.post(
            reverse('faxflow'),
            {
                'name': 'Jane Doe',
                'practice_name': 'Sample Family Practice',
                'email': 'jane@example.com',
                'phone': '555-0100',
                'notes': 'We receive about 40 faxes a day and sort them by hand.',
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn('FaxFlow Free Trial Request', mail.outbox[0].subject)

    def test_trial_form_post_minimal(self):
        # Only name, practice and phone are required.
        response = self.client.post(
            reverse('faxflow'),
            {
                'name': 'Jane Doe',
                'practice_name': 'Sample Family Practice',
                'phone': '555-0100',
            },
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn('Phone: 555-0100', mail.outbox[0].body)
        self.assertIn('Email: (not provided)', mail.outbox[0].body)

    def test_trial_form_rejects_bad_email(self):
        form = FaxFlowTrialForm({
            'name': 'Jane Doe',
            'practice_name': 'Sample Family Practice',
            'phone': '555-0100',
            'email': 'not-an-email',
        })
        self.assertFalse(form.is_valid())
        self.assertIn('email', form.errors)

    @override_settings(DEBUG=False)
    def test_faxflow_page_loads(self):
        # Django 4.2's test client template instrumentation breaks on Python 3.14
        # (Context.__copy__). Skip full render assert on that combo.
        if sys.version_info >= (3, 14):
            self.skipTest('Django 4.2 template Context.copy is incompatible with Python 3.14')
        response = self.client.get(reverse('faxflow'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Stop sorting faxes by hand.')
        self.assertContains(response, 'youtube-nocookie.com/embed/ACt58JIdtZQ')
        self.assertContains(response, 'Start a free trial')
        self.assertContains(response, 'tel:7608011172')
        self.assertNotContains(response, 'pilot')
        self.assertNotContains(response, 'Pilot')

    def test_faxflow_page_makes_no_compliance_claim(self):
        # FaxFlow is not HIPAA compliant yet (owner, 2026-12-13). The page must not say or imply it is.
        if sys.version_info >= (3, 14):
            self.skipTest('Django 4.2 template Context.copy is incompatible with Python 3.14')
        body = self.client.get(reverse('faxflow')).content.decode().lower()
        for banned in ('hipaa-compliant', 'hipaa compliant', 'hipaa compliance', 'soc 2', 'certified'):
            self.assertNotIn(banned, body)


class FaxFlowSecurityPageTests(TestCase):
    """The Security & Privacy page states only confirmed facts. FaxFlow is not HIPAA
    compliant yet (owner, 2026-12-13), so no compliance or certification wording is allowed."""

    BANNED = (
        'hipaa', 'compliant', 'compliance', 'soc 2', 'soc2', 'certified', 'certification',
        'encrypt', 'free trial', '30 days', '30-day', '$', 'per month', 'guarantee',
        '42 cfr', 'bank-level', 'military-grade', '100%',
    )

    def setUp(self):
        if sys.version_info >= (3, 14):
            self.skipTest('Django 4.2 template Context.copy is incompatible with Python 3.14')

    def test_url(self):
        self.assertEqual(reverse('faxflow_security'), '/tophealthcare/security/')

    def test_page_loads_with_core_sections(self):
        response = self.client.get(reverse('faxflow_security'))
        self.assertEqual(response.status_code, 200)
        for text in ('Security &amp; Privacy', 'Our own AI', 'Your staff stay in control',
                     'A signed agreement first', 'Start with one clinic', 'Who we are',
                     'Parte LLC dba TopSoftware', '1702 E Behrend Drive, Phoenix, AZ 85024',
                     'tel:7608011172', 'isaacchaidez@topsoftware.tech',
                     'planned and not built yet', 'href="/sign-now/#baa"'):
            self.assertContains(response, text)

    def test_page_makes_no_unconfirmed_claims(self):
        html = self.client.get(reverse('faxflow_security')).content.decode()
        # Only the page's own words: leave out the shared menu, footer and scripts.
        body = html.split('<section class="modern-hero', 1)[1].split('<footer', 1)[0].lower()
        for banned in self.BANNED:
            with self.subTest(banned=banned):
                self.assertNotIn(banned, body)

    def test_faxflow_page_links_to_security_page(self):
        self.assertContains(self.client.get(reverse('faxflow')), 'href="/tophealthcare/security/"')

    def test_sitemap_lists_security_page(self):
        self.assertContains(self.client.get(reverse('sitemap')), '/tophealthcare/security/')

    def test_sign_now_offers_the_baa_and_keeps_work_order_default(self):
        html = self.client.get(reverse('sign_now')).content.decode()
        self.assertIn('data-tsform="baa"', html)
        self.assertIn('BUSINESS ASSOCIATE AGREEMENT', html)
        self.assertIn('Parte LLC dba TopSoftware', html)
        self.assertIn('setForm("workorder");', html)          # All Home default unchanged
        self.assertIn('<body data-business="allhome">', html)

    def test_baa_can_be_sent_to_the_practice_to_sign_remotely(self):
        html = self.client.get(reverse('sign_now')).content.decode()
        self.assertIn('id="baa-send">Send to the practice to sign remotely</button>', html)
        self.assertIn('var BAA_REMOTE_URL = "https://topsoftware-sign.netlify.app/";', html)
        self.assertIn('k:"baa"', html)
        # A clinic that opens /sign-now/#baa from the Security page never sees the send button.
        self.assertIn('body[data-baa-direct] #baa-send, body[data-baa-direct] #baa-send-box{display:none}', html)
        # The existing contract send button and link are unchanged.
        self.assertIn('id="btn-send">Send to customer to sign remotely</button>', html)
        self.assertIn('var REMOTE_SIGN_URL = "https://topsoftware-sign.netlify.app/";', html)

    def test_baa_send_box_makes_no_claims(self):
        html = self.client.get(reverse('sign_now')).content.decode()
        box = html.split('id="baa-send-box"', 1)[1].split('id="baa-new"', 1)[0].lower()
        for banned in ('hipaa', 'compliant', 'compliance', 'certified', 'encrypt', 'secure', 'guarantee', '$'):
            with self.subTest(banned=banned):
                self.assertNotIn(banned, box)
