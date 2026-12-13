import logging

from django.conf import settings
from django.contrib import messages
from django.core.mail import EmailMessage
from django.shortcuts import redirect, render

from .forms import ContactForm

logger = logging.getLogger(__name__)

# Where contact form messages are delivered. Override with CONTACT_NOTIFICATION_EMAIL in settings.
DEFAULT_CONTACT_NOTIFICATION_EMAIL = 'isaacchaidez@topsoftware.tech'

SUCCESS_TEXT = "Thanks, your message was sent. We'll get back to you within 24 hours."
SEND_ERROR_TEXT = (
    "Sorry, we couldn't send your message just now. "
    "Please call (760) 801-1172 or email isaacchaidez@topsoftware.tech."
)


def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            # Honeypot filled in: treat as spam. Show the normal thank-you, send nothing.
            if form.cleaned_data.get("website"):
                messages.success(request, SUCCESS_TEXT)
                return redirect("contact")

            name = form.cleaned_data["name"]
            email = form.cleaned_data["email"]
            phone = form.cleaned_data["phone"]
            message = form.cleaned_data["message"]
            consultation_time = form.cleaned_data.get("consultation_time")
            if consultation_time:
                consultation_text = consultation_time.strftime("%A, %B %d, %Y at %I:%M %p")
            else:
                consultation_text = "Not given"

            recipient = getattr(
                settings, "CONTACT_NOTIFICATION_EMAIL", DEFAULT_CONTACT_NOTIFICATION_EMAIL
            )
            notification = EmailMessage(
                subject=f"New Contact Message from {name}",
                body=(
                    f"Name: {name}\n"
                    f"Email: {email}\n"
                    f"Phone: {phone}\n"
                    f"Preferred consultation time (as the visitor entered it): {consultation_text}\n\n"
                    f"Message:\n{message}"
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[recipient],
                reply_to=[email],
            )
            try:
                notification.send(fail_silently=False)
            except Exception:
                logger.exception("Contact form email failed to send")
                messages.error(request, SEND_ERROR_TEXT)
                return render(request, "contact.html", {"form": form})

            messages.success(request, SUCCESS_TEXT)
            return redirect("contact")
    else:
        form = ContactForm()

    return render(request, "contact.html", {"form": form})
