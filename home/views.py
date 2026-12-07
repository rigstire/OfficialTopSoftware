from django.http import HttpResponse
from django.shortcuts import render
from django.urls import reverse


def home_view(request):
    return render(request, "index.html")


def about_view(request):
    return render(request, "about.html")


def privacy_view(request):
    return render(request, "privacy.html")


def terms_view(request):
    return render(request, "terms.html")


# Public pages listed for search engines (URL names). Payment pages are left out on purpose.
SITEMAP_URL_NAMES = [
    "home",
    "about",
    "faxflow",
    "pricing",
    "portfolio",
    "media_portfolio",
    "contact",
    "sales_application",
    "privacy",
    "terms",
]


def _site_root(request):
    host = request.get_host()
    is_local = host.split(":")[0] in ("localhost", "127.0.0.1", "testserver")
    scheme = "http" if is_local else "https"
    return f"{scheme}://{host}"


def sitemap_view(request):
    root = _site_root(request)
    entries = "".join(
        f"  <url><loc>{root}{reverse(name)}</loc></url>\n" for name in SITEMAP_URL_NAMES
    )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{entries}"
        "</urlset>\n"
    )
    return HttpResponse(xml, content_type="application/xml")


def robots_view(request):
    lines = [
        "User-agent: *",
        "Disallow: /admin/",
        "Disallow: /payments/",
        "",
        f"Sitemap: {_site_root(request)}{reverse('sitemap')}",
        "",
    ]
    return HttpResponse("\n".join(lines), content_type="text/plain")
