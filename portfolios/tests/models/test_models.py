from decimal import Decimal

from django.test import TestCase

from portfolios.tests.factories import AssetFactory, PortfolioFactory, PortfolioAssetFactory, PriceFactory


class AssetTests(TestCase):
    def test_asset_creation_and_str(self):
        asset = AssetFactory(name="EEUU")
        self.assertEqual(str(asset), "EEUU")
        self.assertEqual(asset.name, "EEUU")

    def test_asset_unique_name(self):
        AssetFactory(name="EEUU")
        with self.assertRaises(Exception):
            AssetFactory(name="EEUU")


class PortfolioTests(TestCase):
    def test_portfolio_creation_and_str(self):
        portfolio = PortfolioFactory(name="Portfolio 1")
        self.assertEqual(str(portfolio), "Portfolio 1")
        self.assertEqual(portfolio.initial_value, 1000000000)

    def test_portfolio_unique_name(self):
        PortfolioFactory(name="Portfolio 1")
        with self.assertRaises(Exception):
            PortfolioFactory(name="Portfolio 1")


class PortfolioAssetTests(TestCase):
    def test_portfolio_asset_creation_and_unique(self):
        pa = PortfolioAssetFactory()
        self.assertIsNotNone(pa.portfolio)
        self.assertIsNotNone(pa.asset)
        self.assertEqual(pa.initial_weight, Decimal("0.1"))

    def test_portfolio_asset_unique_together(self):
        pa1 = PortfolioAssetFactory()
        with self.assertRaises(Exception):
            PortfolioAssetFactory(
                portfolio=pa1.portfolio,
                asset=pa1.asset,
            )


class PriceTests(TestCase):
    def test_price_creation_and_unique(self):
        price = PriceFactory()
        self.assertIsNotNone(price.asset)
        self.assertEqual(price.value, 100.0)

    def test_price_unique_together(self):
        asset = AssetFactory()
        PriceFactory(asset=asset, date="2022-02-15")
        with self.assertRaises(Exception):
            PriceFactory(asset=asset, date="2022-02-15")
