from io import StringIO
from django.core.management import call_command
from django.test import TestCase

from portfolios.models import Asset, Portfolio, PortfolioAsset, Price


class LoadDataCommandTests(TestCase):
    def test_load_data_creates_records(self):
        out = StringIO()
        call_command("load_data", stdout=out)

        self.assertEqual(Asset.objects.count(), 17)
        self.assertEqual(Portfolio.objects.count(), 2)
        self.assertEqual(PortfolioAsset.objects.count(), 34)
        self.assertGreater(Price.objects.count(), 0)

        portfolio1 = Portfolio.objects.get(name="Portfolio 1")
        self.assertEqual(portfolio1.initial_value, 1000000000)

        portfolio2 = Portfolio.objects.get(name="Portfolio 2")
        self.assertEqual(portfolio2.initial_value, 1000000000)

        for pa in PortfolioAsset.objects.filter(portfolio=portfolio1):
            pa.refresh_from_db()
            self.assertGreaterEqual(pa.initial_quantity, 0)
