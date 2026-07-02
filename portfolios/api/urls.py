from django.urls import path

from portfolios.api.views import PortfolioDataView

urlpatterns = [
    path(
        "portfolio/<int:portfolio_id>/",
        PortfolioDataView.as_view(),
        name="portfolio-data",
    ),
]
