from django.urls import path
from django.views.generic import RedirectView

from .views import contact_view

urlpatterns = [
    path("contact/", contact_view, name="contact"),
    # Old success address had no page behind it; send it back to the contact page.
    path("contact/success/", RedirectView.as_view(pattern_name="contact", permanent=False), name="contact_success"),
]
