from django.urls import path
from .views import (
    about_view,
    home_view,
    privacy_view,
    robots_order_view,
    robots_page_view,
    robots_view,
    sign_now_view,
    sitemap_view,
    terms_view,
)

urlpatterns = [
    path("", home_view, name="home"),
    path("about/", about_view, name="about"),
    path("privacy/", privacy_view, name="privacy"),
    path("terms/", terms_view, name="terms"),
    path("robots/", robots_page_view, name="robots_page"),
    path("robots/order/", robots_order_view, name="robots_order"),
    path("robots/order/<slug:slug>/", robots_order_view, name="robots_order_robot"),
    path("sign-now/", sign_now_view, name="sign_now"),
    path("sitemap.xml", sitemap_view, name="sitemap"),
    path("robots.txt", robots_view, name="robots"),
]
