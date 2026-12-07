from django import forms


class ContactForm(forms.Form):
    name = forms.CharField(
        max_length=255,
        required=True,
        error_messages={'required': 'Please enter your name.'},
    )
    email = forms.EmailField(
        required=True,
        error_messages={
            'required': 'Please enter your email address.',
            'invalid': 'Please enter a valid email address.',
        },
    )
    phone = forms.CharField(
        max_length=20,
        required=True,
        error_messages={'required': 'Please enter your phone number.'},
    )
    message = forms.CharField(
        required=True,
        max_length=5000,
        error_messages={'required': 'Please write a short message.'},
    )
    # Optional. The page sends it as a datetime-local value (e.g. 2026-12-08T14:30).
    consultation_time = forms.DateTimeField(
        required=False,
        input_formats=['%Y-%m-%dT%H:%M', '%Y-%m-%dT%H:%M:%S', '%Y-%m-%d %H:%M'],
        error_messages={'invalid': 'Please pick a valid date and time, or leave it blank.'},
    )
    # Spam guard: hidden from people, so only bots fill it in. Needs no keys.
    website = forms.CharField(required=False, max_length=255)
