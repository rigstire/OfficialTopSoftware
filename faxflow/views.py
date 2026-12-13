import logging

from django.conf import settings
from django.contrib import messages
from django.core.mail import EmailMessage
from django.shortcuts import render, redirect

from .forms import FaxFlowTrialForm

logger = logging.getLogger(__name__)

# Where free trial requests are delivered. Same setting the contact form uses.
DEFAULT_NOTIFICATION_EMAIL = 'isaacchaidez@topsoftware.tech'

SEND_ERROR_TEXT = (
    "Sorry, we couldn't send your request just now. "
    "Please call (760) 801-1172 or email isaacchaidez@topsoftware.tech."
)


def faxflow_view(request):
    if request.method == 'POST':
        form = FaxFlowTrialForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            practice_name = form.cleaned_data['practice_name']
            phone = form.cleaned_data['phone']
            visitor_email = form.cleaned_data['email']
            email = visitor_email or '(not provided)'
            notes = form.cleaned_data['notes'] or '(not provided)'

            recipient = getattr(
                settings, 'CONTACT_NOTIFICATION_EMAIL', DEFAULT_NOTIFICATION_EMAIL
            )
            notification = EmailMessage(
                subject=f'FaxFlow Free Trial Request from {name} ({practice_name})',
                body=(
                    f'Name: {name}\n'
                    f'Practice: {practice_name}\n'
                    f'Phone: {phone}\n'
                    f'Email: {email}\n\n'
                    f'Notes:\n{notes}'
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[recipient],
                reply_to=[visitor_email] if visitor_email else None,
            )
            try:
                notification.send(fail_silently=False)
            except Exception:
                # Mail is down: keep what the visitor typed and tell them how to reach us.
                logger.exception('FaxFlow free trial email failed to send')
                messages.error(request, SEND_ERROR_TEXT)
                return render(request, 'faxflow.html', {'form': form})

            messages.success(
                request,
                'Thanks — we received your free trial request and will follow up soon.',
            )
            return redirect('faxflow')
    else:
        form = FaxFlowTrialForm()

    return render(request, 'faxflow.html', {'form': form})
