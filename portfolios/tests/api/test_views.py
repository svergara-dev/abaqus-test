import json
from decimal import Decimal
from django.test import TestCase, Client

from portfolios.models import Asset, Portfolio, PortfolioAsset, Price
from portfolios.tests.factories import AssetFactory, PortfolioFactory, PortfolioAssetFactory, PriceFactory


class PortfolioDataViewTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.portfolio = PortfolioFactory(
            name="Test Portfolio",
            initial_value=Decimal("1000000"),
        )
        self.asset = AssetFactory(name="Test Asset")

        PortfolioAssetFactory(
            portfolio=self.portfolio,
            asset=self.asset,
            initial_weight=Decimal("1.0"),
            initial_quantity=Decimal("10000"),
        )

        PriceFactory(asset=self.asset, date="2022-02-15", value=Decimal("100"))
        PriceFactory(asset=self.asset, date="2022-02-16", value=Decimal("110"))

    def test_api_returns_200_with_valid_params(self):
        response = self.client.get(
            f"/api/portfolio/{self.portfolio.id}/",
            {"fecha_inicio": "2022-02-15", "fecha_fin": "2022-02-16"},
        )
        self.assertEqual(response.status_code, 200)

    def test_api_returns_400_without_dates(self):
        response = self.client.get(f"/api/portfolio/{self.portfolio.id}/")
        self.assertEqual(response.status_code, 400)

    def test_api_returns_404_with_invalid_portfolio(self):
        response = self.client.get(
            "/api/portfolio/9999/",
            {"fecha_inicio": "2022-02-15", "fecha_fin": "2022-02-16"},
        )
        self.assertEqual(response.status_code, 404)

    def test_api_returns_correct_structure(self):
        response = self.client.get(
            f"/api/portfolio/{self.portfolio.id}/",
            {"fecha_inicio": "2022-02-15", "fecha_fin": "2022-02-16"},
        )
        data = response.json()

        self.assertIn("portfolio", data)
        self.assertIn("portfolio_id", data)
        self.assertIn("start_date", data)
        self.assertIn("end_date", data)
        self.assertIn("data", data)

        self.assertEqual(data["portfolio"], "Test Portfolio")
        self.assertEqual(data["portfolio_id"], self.portfolio.id)
        self.assertEqual(len(data["data"]), 2)

        first_day = data["data"][0]
        self.assertIn("date", first_day)
        self.assertIn("value", first_day)
        self.assertIn("weights", first_day)
