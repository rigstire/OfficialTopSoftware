from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from .forms import FaxFlowTrialForm


def faxflow_view(request):
    if request.method == 'POST':
        form = FaxFlowTrialForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            practice_name = form.cleaned_data['practice_name']
            phone = form.cleaned_data['phone']
            email = form.cleaned_data['email'] or '(not provided)'
            notes = form.cleaned_data['notes'] or '(not provided)'

            send_mail(
                subject=f'FaxFlow Free Trial Request from {name} ({practice_name})',
                message=(
                    f'Name: {name}\n'
                    f'Practice: {practice_name}\n'
                    f'Phone: {phone}\n'
                    f'Email: {email}\n\n'
                    f'Notes:\n{notes}'
                ),
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[settings.EMAIL_HOST_USER],
                fail_silently=False,
            )

            messages.success(
                request,
                'Thanks — we received your free trial request and will follow up soon.',
            )
            return redirect('faxflow')
    else:
        form = FaxFlowTrialForm()

    return render(request, 'faxflow.html', {'form': form})


def faxflow_security_view(request):
    """Plain-words Security & Privacy page for FaxFlow. Only states what is confirmed.
    FaxFlow is not HIPAA compliant yet, so the page makes no compliance claim (owner, 2026-12-13)."""
    return render(request, 'faxflow_security.html')
