from decimal import Decimal
from django.test import TestCase

from portfolios.models import Asset, Portfolio, PortfolioAsset, Price
from portfolios.selectors.portfolio import get_portfolio_value
from portfolios.tests.factories import AssetFactory, PortfolioFactory, PortfolioAssetFactory, PriceFactory


class GetPortfolioValueTests(TestCase):
    def setUp(self):
        self.portfolio = PortfolioFactory(
            name="Test Portfolio",
            initial_value=Decimal("1000000"),
        )
        self.asset1 = AssetFactory(name="Asset 1")
        self.asset2 = AssetFactory(name="Asset 2")

        PortfolioAssetFactory(
            portfolio=self.portfolio,
            asset=self.asset1,
            initial_weight=Decimal("0.6"),
            initial_quantity=Decimal("6000"),
        )
        PortfolioAssetFactory(
            portfolio=self.portfolio,
            asset=self.asset2,
            initial_weight=Decimal("0.4"),
            initial_quantity=Decimal("4000"),
        )

        PriceFactory(asset=self.asset1, date="2022-02-15", value=Decimal("100"))
        PriceFactory(asset=self.asset2, date="2022-02-15", value=Decimal("100"))
        PriceFactory(asset=self.asset1, date="2022-02-16", value=Decimal("110"))
        PriceFactory(asset=self.asset2, date="2022-02-16", value=Decimal("95"))

    def test_get_portfolio_value_success(self):
        result = get_portfolio_value(
            portfolio_id=self.portfolio.id,
            start_date="2022-02-15",
            end_date="2022-02-16",
        )

        self.assertEqual(len(result), 2)

        day1 = result[0]
        self.assertEqual(day1["date"], "2022-02-15")
        self.assertAlmostEqual(day1["value"], 1000000, places=2)

        day2 = result[1]
        self.assertEqual(day2["date"], "2022-02-16")
        expected_value = 6000 * 110 + 4000 * 95
        self.assertAlmostEqual(day2["value"], expected_value, places=2)

    def test_get_portfolio_value_empty_date_range(self):
        result = get_portfolio_value(
            portfolio_id=self.portfolio.id,
            start_date="2023-01-01",
            end_date="2023-01-31",
        )
        self.assertEqual(len(result), 0)

    def test_get_portfolio_value_nonexistent_portfolio(self):
        with self.assertRaises(Portfolio.DoesNotExist):
            get_portfolio_value(
                portfolio_id=9999,
                start_date="2022-02-15",
                end_date="2022-02-16",
            )

    def test_initial_value_matches_loaded_data(self):
        result = get_portfolio_value(
            portfolio_id=self.portfolio.id,
            start_date="2022-02-15",
            end_date="2022-02-15",
        )
        self.assertEqual(len(result), 1)
        self.assertAlmostEqual(result[0]["value"], 1000000, places=2)
