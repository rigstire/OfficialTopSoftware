from pathlib import Path

from django.http import HttpResponse
from django.shortcuts import render
from django.template.loader import render_to_string
from django.templatetags.static import static
from django.urls import reverse


def home_view(request):
    return render(request, "index.html")


def about_view(request):
    return render(request, "about.html")


def privacy_view(request):
    return render(request, "privacy.html")


def terms_view(request):
    return render(request, "terms.html")


# Sign Now: a standalone signing page. The file itself is served as written
# (not run through the template engine) so its script is not altered; the
# shared site menu is added around it.
SIGN_NOW_FILE = Path(__file__).resolve().parent / "sign_now" / "sign-now.html"

SIGN_NOW_HEAD = """
  <link rel="stylesheet" href="{css}?v=5" />
  <script src="{js}"></script>
  <style>
    .navbar{{background:#0b0b14 !important}}
    .sign-overlay{{z-index:3000 !important}}
  </style>
</head>"""


def sign_now_view(request):
    page = SIGN_NOW_FILE.read_text(encoding="utf-8")
    head = SIGN_NOW_HEAD.format(
        css=static("css/navbar.css"), js=static("js/navbar.js")
    )
    navbar = render_to_string("navbar.html", request=request)
    page = page.replace("</head>", head, 1)
    marker = '<body data-business="allhome">'
    page = page.replace(marker, marker + "\n" + navbar, 1)
    return HttpResponse(page, content_type="text/html; charset=utf-8")


# Public pages listed for search engines (URL names). Payment pages are left out on purpose.
SITEMAP_URL_NAMES = [
    "home",
    "about",
    "tophealthcare",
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
