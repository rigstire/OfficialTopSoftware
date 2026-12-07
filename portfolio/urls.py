from django.urls import path
from .views import portfolio_view, media_portfolio_view

urlpatterns = [
    path("portfolio", portfolio_view, name="portfolio"),
    path("media", media_portfolio_view, name="media_portfolio"),
]
