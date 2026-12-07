from django import forms


class FaxFlowTrialForm(forms.Form):
    name = forms.CharField(
        max_length=255,
        required=True,
        widget=forms.TextInput(attrs={
            'placeholder': 'Your name',
            'class': 'cs-input',
            'autocomplete': 'name',
        }),
    )
    practice_name = forms.CharField(
        max_length=255,
        required=True,
        label='Practice name',
        widget=forms.TextInput(attrs={
            'placeholder': 'Practice or clinic name',
            'class': 'cs-input',
            'autocomplete': 'organization',
        }),
    )
    phone = forms.CharField(
        max_length=20,
        required=True,
        widget=forms.TextInput(attrs={
            'placeholder': 'Phone number',
            'class': 'cs-input',
            'autocomplete': 'tel',
        }),
    )
    email = forms.EmailField(
        required=False,
        label='Email (optional)',
        widget=forms.EmailInput(attrs={
            'placeholder': 'Work email',
            'class': 'cs-input',
            'autocomplete': 'email',
        }),
    )
    notes = forms.CharField(
        required=False,
        max_length=1000,
        label='Anything we should know? (optional)',
        widget=forms.Textarea(attrs={
            'placeholder': 'For example, the best time to call. No patient information, please.',
            'class': 'cs-input cs-textarea',
            'rows': 3,
        }),
    )
