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
